#cd C:\Users\toneg\v-a
#python video.py
import cv2
import matplotlib
def main():
    siryo_num = 1
    siki = 50
    filename = f'600fps/{siryo_num}_600_cut.mp4'
    video_src = cv2.VideoCapture(filename)

    # 動画ファイルを開く
    cap = cv2.VideoCapture(filename)
    if not cap.isOpened():
        print("動画ファイルを開けませんでした。")
        exit()

    # 各種プロパティーを取得
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))  # フレームの幅
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))  # フレームの高さ
    fps = float(cap.get(cv2.CAP_PROP_FPS))  # FPS
    frame_cnt = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))#総フレーム数
    print(f'width={frame_width}, height={frame_height}')
    print(f'fps={fps}, 総フレーム数={frame_cnt}')
    middle = frame_cnt/2


    # VideoWriter を作成する。
    output_file = f'600fps/{siryo_num}_2.avi'  # 保存する動画ファイル名
    fourcc = cv2.VideoWriter_fourcc(*'xvid')  # 動画のコーデックを指定
    out = cv2.VideoWriter(output_file, fourcc, fps, (frame_width, frame_height))

    all_center_x=[]
    all_center_y=[]
    draw_frame=[]#矩形を描画したフレーム
    now_frame_cnt = 0
    while cap.isOpened():
        # フレームを1つ読み込む
        ret, img_src = cap.read()
        now_frame_cnt = now_frame_cnt + 1
        
        
        # 動画の最後に到達したら終了
        if not ret:
            break
        
        # 画像処理を施す（例：グレースケール変換）
        gray_frame = cv2.cvtColor(img_src, cv2.COLOR_BGR2GRAY)
        ret,img_otsu = cv2.threshold(gray_frame, 0, 255, cv2.THRESH_OTSU)#大津の二値化ret:閾値
        height, width, ch = img_src.shape#rows:縦画素数, cols:横画素数, ch:チャンネル数
        contours, hierarchy = cv2.findContours(img_otsu, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE )#輪郭検出contours:輪郭
        #cv2.line(img_src, (0, 700), (1920, 700), (255, 0, 0), thickness=4, lineType=cv2.LINE_8)
        cv2.rectangle(img_src,(0, 0),(1920, 700),(0,255,255),thickness = 4)#処理範囲

        for num in range(len(contours)):
            if len(contours[num]) > siki:#輪郭矩形描画
                con = contours[num]#num番の輪郭について
                #print(f'\n輪郭の番号:{num}')
                #print(f'(x,y)が{len(con)}コ')
                con = contours[num]#num番の輪郭について
                x_max = 0
                #x_min = height
                x_min = width
                y_max = 0
                #y_min = width
                y_min = height
                for i in range(len(con)):
                    x = con[i][0][0]
                    y = con[i][0][1]
                    if x_max < x:
                        x_max=x
                    elif x_min > x:
                        x_min = x
                    if y_max < y:
                        y_max = y
                    elif y_min > y:
                        y_min = y
                center_x = (x_max + x_min) / 2
                center_y = (y_max + y_min) / 2
                #print(f'area={area}')
                

                if y_max < 700:#画像処理を行う範囲の指定
                    cv2.drawContours(img_src, contours, num, (0, 0, 255), 2)#B:0, G:0, R:255輪郭描画 
                    cv2.rectangle(img_src,(x_max, y_max),(x_min, y_min),(0,255,0),thickness = 5)#外接矩形
                    cv2.circle(img_src, (int(center_x), int(center_y)), 8, (0, 255, 0), thickness = -1)#重心に点
                    text=f'center:({center_x},{center_y})'
                    cv2.putText(img_src, text, (900,70),cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,0), thickness = 2)#重心座標
                    all_center_x.append(center_x)
                    all_center_y.append(center_y)
                    draw_frame.append(now_frame_cnt)
        text=f'frame:{now_frame_cnt}/{frame_cnt}'
        cv2.putText(img_src, text, (10,70),cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,0), thickness = 2)
        # 動画にフレームを書き込む
        out.write(img_src)

    # リソースを解放して終了
    cap.release()
    out.release()

    with open(f'600fps/{siryo_num}_center_x.txt', 'w') as f:
        for d in all_center_x:
            f.write("%s\n" % d)
    with open(f'600fps/{siryo_num}_draw_frame.txt', 'w') as f:
        for d in draw_frame:
            f.write("%s\n" % d)
    


if __name__=='__main__':
    main()