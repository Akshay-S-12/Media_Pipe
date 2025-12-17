import mediapipe as mp
import cv2
#handlandmark detection
mp_hands=mp.solutions.hands #hand landmark model
mp_draw=mp.solutions.drawing_utils #draw landmarks
data=mp_hands.Hands(max_num_hands=1)
video=cv2.VideoCapture(0)
while True:
    suc,img=video.read()
    img1=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result=data.process(img1)
    #print(result.multi_hand_landmarks)
    tip_ids=[4,8,12,16,20]
    lmlist=[]
    if result.multi_hand_landmarks:
        for handlms in result.multi_hand_landmarks:
            for id,lm in enumerate(handlms.landmark):
                cx=lm.x
                cy=lm.y
                lmlist.append([id,cx,cy])
                #all fingers except thumb
                if len(lmlist)!=0 and len(lmlist)==21:
                    fingercount=[]
                    #thumb
                    if lmlist[12][1]<lmlist[20][1]:
                        if lmlist[4][1]>lmlist[3][1]:
                            fingercount.append(0)
                        else:
                            fingercount.append(1)
                    else:
                        if lmlist[4][1]<lmlist[3][1]:
                            fingercount.append(0)
                        else:
                            fingercount.append(1)    
                    for i in range(1,5):
                        if lmlist[tip_ids[i]][2]>lmlist[tip_ids[i]-2][2]:
                            fingercount.append(0)
                        else:
                            fingercount.append(1)  
                    #print(fingercount)   
                    if len(fingercount)!=0:
                        fingercount1=fingercount.count(1)
                    print(fingercount1)  
                    cv2.putText(img,"count: " + str(fingercount1),(50,50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)  

                    
            mp_draw.draw_landmarks(img,handlms,mp_hands.HAND_CONNECTIONS)
            
        
    cv2.imshow("hands",img)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break


video.release()
cv2.destroyAllWindows()  