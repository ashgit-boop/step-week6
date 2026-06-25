### No.6のためのプログラム

### １つのpathをとことんよくしていこう
### 1つのランダムに選んだstartから貪欲法でパスを選ぶ、2-opt、3-optで改善（それぞれ（ほぼ）全通り試す）
### 30分くらい
### 局所最適解からは逃げられない
# tsp_for6_3.pyではtsp_for6_2.pyでの変更点(breakを消した)に加えて、6にも7のnear_opt_3を導入してみた。

import math,copy,time ,random

# 貪欲法
# 繋ぎ変える（向きに注意）

## start = 1373で決め打ち3-opt
## 3-optのfor文のlen(path)を短くするか、head_id,middle_id,tale_idをランダム生成して当たっていく?

def read_input(filename):
    with open(filename) as f:
        cities = []
        for line in f.readlines()[1:]:  # Ignore the first line.
            xy = line.split(',')
            cities.append((float(xy[0]), float(xy[1])))
        return cities

# citiesの各間最短距離を記録 、計算量O(N^2)、空間計算量O(N^2)
def make_min_distance_dict(cities):
    # 各街間の距離を保持 {..., city : {city1:dist1, city2:dist2, ... }, ...} # 同じ二組の街の距離が格納されるが、そっちの方が使い勝手がいいかもしれない
    city_distances = {} 

    for city_index, city in enumerate(cities):    
        x1 = city[0]
        y1 = city[1]
        city_distances[city_index] = {}
        
        for next_city in cities:
            next_city_index = cities.index(next_city)
            if city_index == next_city_index:
                continue
            else:
                x2 = next_city[0]
                y2 = next_city[1]
                # ２つの街の距離を出す
                distance = math.sqrt((x1-x2)**2 + (y1-y2)**2) 
                city_distances[city_index][next_city_index] = distance      
            
            # 各辞書の中身（距離）を昇順にソート             
        city_distances[city_index] = dict(sorted(city_distances[city_index].items(),key=lambda x:x[1]))
    return city_distances
    
    
# ある点から一番近い点を追っていく（一度行った場所は行かない）、貪欲法    
def greedy(city_distances,w_file): 
    
    best_total = float('inf')
    best_path = []
    #start_time = time.time()
    
    while 1:
        #start = random.randint(0,len(city_distances))
        start = 1373
        print(f"start:{start}")
             
        tmp = start
        path = []

        total = 0 # tmpから始まった時の道のりの総距離
        visited = {}   # 行った点は番号で記録 {number:True}
        for cnt in range(len(city_distances)):
            tmp_city_distances_list = list(city_distances[tmp].items())

            visited[tmp] = True
            
            # nextはtmpから最小距離の点
            next = tmp_city_distances_list[0][0]
        
            if next not in visited:
                total += tmp_city_distances_list[0][1]
                tmp = next
        
            else: # 最小の点にすでに訪れていた時
                # このfor文の中でvisitedに入っていないnextが見つからなかったときは終わり

                # 距離が一番近い点ではない点に移動する
                for idx in range(1,len(city_distances)-1): # len(city_distance)のままだと、tmp以外の点はlen(city_distance)-1こしかないからout_of_indexを食らう
                    next = tmp_city_distances_list[idx][0]
                
                    if next not in visited: 
                       
                        total += tmp_city_distances_list[idx][1]
                        tmp = next
                        break
                
                    else: # 
                        continue                 
                    
        # 最後にゴールからスタートに戻ってくるときの距離を足す
        total += city_distances[tmp][start]
        path = list(visited.keys()) + [start]
        
        # 2_optを実行
        opt2_path,opt2_total = opt_2(city_distances,path)
        print("Finished 2-opt!!")
        print(f"op2_total : {opt2_total}")
        opt3_path,opt3_total = near_opt_3(city_distances,opt2_path)
        
        total = opt3_total
            
        if best_total > total:
            best_path = opt3_path
            best_total = total            
    
        print(f"best_total:{best_total}")

        if start == start:
            break

    print(f"\nbest_total:{best_total}")       
    with open(w_file,"w") as fw:
        fw.write("index\n")
        fw.write("\n".join(map(str, best_path)) + "\n") 
        print(f"\nFinished writing!!")
        
        return #best_path


# 道順を出力するときのフォーマットを整える
def format_tour(tour):
    return 'index\n' + '\n'.join(map(str, tour))


# format_tourで作った道順フォーマットを出力
def print_tour(tour):
    print(format_tour(tour))
    
# 3-optを実装
def near_opt_3(city_distances,old_path):
    path = copy.copy(old_path)
    length = len(path)
    opt3_total = 0
    head_next_to_middle_path = []
    middle_next_to_tale_path = []
    tale_next_to_last_path =[]
    TIMES = 2000000
    better = True


    near_cities = make_near_cities(city_distances)
    
    #print("opt-3")
    
    #while(better):
        #better = False
        
        # 改善されたときだけcity名からpathでの位置がわかるような辞書を作成、ここで更新
    path_position = {}
    for path_idx,city in enumerate(path):
        path_position[city] = path_idx
            
    for cnt in range(TIMES):
        #print(f"cnt:{cnt}")
        head_id = random.randint(0,len(city_distances)-6)
        head_next_id = head_id + 1
        head = path[head_id]
        head_next = path[head_next_id]
        
        for middle in near_cities[head]:
            
            middle_id = path_position[middle]
            if middle_id <= head_next_id or middle_id == len(path)-1:
                    continue
            middle_next_id = middle_id + 1
            middle_next = path[middle_next_id]
                
            for tale in near_cities[middle]:
                tale_id = path_position[tale]
                    
                if tale_id == len(path)-1 or tale_id <= middle_next_id:
                    continue
                tale_next_id = tale_id + 1
                tale_next = path[tale_next_id]

                #better = False
                    
                # 2-optと同じ辺の変更の仕方は飛ばしていい->いやでも2-optは全探索はしていないからやるべきかも
                # dist0は初期状態の距離
                #print(f"middle:{middle}")
                #print(f"tale_next:{tale_next}")
                dist_list = [] # dist0 ~ 4を格納
                
                dist0 = city_distances[head][head_next] + city_distances[middle][middle_next] + city_distances[tale][tale_next]
                dist_list.append(dist0)
        
                dist1 = city_distances[head][middle_next] + city_distances[tale][middle] + city_distances[head_next][tale_next]
                dist_list.append(dist1)
        
                dist2 = city_distances[head][tale] + city_distances[middle_next][head_next] + city_distances[middle][tale_next]
                dist_list.append(dist2)
            
                dist3 = city_distances[head][middle] + city_distances[head_next][tale] + city_distances[middle_next][tale_next]
                dist_list.append(dist3)
            
                dist4 = city_distances[head][middle_next] + city_distances[tale][head_next] + city_distances[middle][tale_next]
                dist_list.append(dist4)

                # 以下の3つは2-optと同じ繋ぎ変えの仕方
                dist5 = city_distances[head][middle] + city_distances[head_next][middle_next] + city_distances[tale][tale_next]
                dist_list.append(dist5)

                dist6 = city_distances[head][head_next] + city_distances[middle][tale] + city_distances[middle_next][tale_next]
                dist_list.append(dist6)

                dist7 = city_distances[head][tale] + city_distances[middle_next][middle] + city_distances[head_next][tale_next]
                dist_list.append(dist7)
            
                # 上の中で最小距離のものをmin_distとする
                min_dist = min(dist_list)
                    
                # min_distがdist0のとき、変更しない
                if min_dist == dist0:
                    continue
                    
                # min_distがdist1の時、この経路になるように繋ぎ変える
                elif min_dist == dist1:
                    #print("dist1")
                    head_next_to_middle_path = copy.copy(list(reversed(path[head_next_id:middle_id+1])))
                    middle_next_to_tale_path = copy.copy(path[middle_next_id:tale_id+1])
                    tale_next_to_last_path = copy.copy(path[tale_next_id:]) 
                
                    path[head_id+1:] = middle_next_to_tale_path + head_next_to_middle_path + tale_next_to_last_path 
                        
                    
                    # min_distがdist2の時、この経路になるように繋ぎ変える
                elif min_dist == dist2:
                    #print("dist2")
                    head_next_to_middle_path = copy.copy(path[head_next_id:middle_id+1])
                    middle_next_to_tale_path = copy.copy(list(reversed(path[middle_next_id:tale_id+1])))
                    tale_next_to_last_path = copy.copy(path[tale_next_id:])
                        
                    path[head_id+1:] = path[head_id+1:] = middle_next_to_tale_path + head_next_to_middle_path + tale_next_to_last_path 
                        
                        
                        # min_distがdist3の時、この経路になるように繋ぎ変える
                elif min_dist == dist3:
                    #print("dist3")
                    head_next_to_middle_path = copy.copy(list(reversed(path[head_next_id:middle_id+1])))
                    middle_next_to_tale_path = copy.copy(list(reversed(path[middle_next_id:tale_id+1])))
                    tale_next_to_last_path = copy.copy(path[tale_next_id:])
                        
                    path[head_id+1:] = head_next_to_middle_path + middle_next_to_tale_path + tale_next_to_last_path
                        
                    # min_distがdist4の時、この経路になるように繋ぎ変える
                elif  min_dist == dist4:
                    #print("dist4")
                    head_next_to_middle_path = copy.copy(path[head_next_id:middle_id+1])
                    middle_next_to_tale_path = copy.copy(path[middle_next_id:tale_id+1])
                    tale_next_to_last_path = copy.copy(path[tale_next_id:])
                        
                    path[head_id+1:] = middle_next_to_tale_path + head_next_to_middle_path + tale_next_to_last_path

                    # min_distがdist5の時、この経路になるように繋ぎ変える
                elif  min_dist == dist5:
                    head_next_to_middle_path = copy.copy(list(reversed(path[head_next_id:middle_id+1])))
                    middle_next_to_tale_path = copy.copy(path[middle_next_id:tale_id+1])
                    tale_next_to_last_path = copy.copy(path[tale_next_id:])

                    path[head_id+1:] =  head_next_to_middle_path + middle_next_to_tale_path + tale_next_to_last_path

                    # min_distがdist6の時、この経路になるように繋ぎ変える
                elif min_dist == dist6:
                    head_next_to_middle_path = copy.copy(path[head_next_id:middle_id+1])
                    middle_next_to_tale_path = copy.copy(list(reversed(path[middle_next_id:tale_id+1])))
                    tale_next_to_last_path =  copy.copy(path[tale_next_id:])

                    path[head_id+1:] = head_next_to_middle_path + middle_next_to_tale_path + tale_next_to_last_path

                    # min_distがdist7の時、この経路になるように繋ぎ変える    
                else:
                    head_next_to_middle_path = copy.copy(list(reversed(path[head_next_id:middle_id+1])))
                    middle_next_to_tale_path = copy.copy(list(reversed(path[middle_next_id:tale_id+1])))
                    tale_next_to_last_path =  copy.copy(path[tale_next_id:])

                    path[head_id+1:] = middle_next_to_tale_path +  head_next_to_middle_path + tale_next_to_last_path
                
                # head,head_nextの値も更新
                head = path[head_id]
                head_next = path[head_next_id]
                #middle = path[middle_id]
                #middle_next = path[middle_next_id]
                
                #assert len(set(path)) == length - 1  
                if len(set(path)) != length - 1:
                    print(f"path:{path}")
                    print(f"length:{length}")
                    print(f"len(set(path)):{len(set(path))}")
                    exit
                            
                # 改善されたときだけcity名からpathでの位置がわかるような辞書を作成、ここで更新
                path_position = {}
                for path_idx,city in enumerate(path):
                    path_position[city] = path_idx
                        
                better = True    
                break    # 一度改善したらbreak
            
            
    for src in range(len(path)-1):
        opt3_total += city_distances[path[src]][path[src+1]]                
                
    return path,opt3_total 

# near_citiesを作る {...,city:[city1,city2,...,city20],...}
def make_near_cities(city_distances):
    SIZE = 20 # 固定じゃなくて割合にする？
    #SIZE = len(city_distances) // 20
    near_cities = {}
    for city in city_distances:
        near_cities[city] = list(city_distances[city])[:SIZE]
    return near_cities    

def opt_2(city_distances,old_path): # 2_optを施したpathとtotalを返す
    opt2_total = 0 
    opt2_path = [] # デバッグ用
    path = copy.copy(old_path)
    length = len(path)
    init_path = copy.copy(path) # デバッグ用
    better = True
    
    # 辺 head - head_nextと、tale - tale_nextが交差しているかを考える。
    # 交差していたら辺 head - taleとhead_next - tale_nextに繋ぎ変える
    # head_nextからtaleの区間の向きも逆にする
    #cnt_bet = 0
    while(better): # 改善（繋ぎ変え）が起こらなくなるまで続ける
        #print(cnt_bet)
        #cnt_bet += 1
        better = False
        for head_idx in range(len(path)-2): #-3?       
            head = path[head_idx]
            head_next = path[head_idx+1]
            #print(f"head_idx:{head_idx} ")
        
            for tale_idx in range(head_idx+2,len(path)-1):
                tale = path[tale_idx]
                tale_next = path[tale_idx+1]

                # 交差しているとき、この４点から成る長方形の対辺に当たるのが辺 head - head_nextとtale - tale_next
                # head_next == tale_next または head == tale だとエラーが起きる
            
                if city_distances[head][head_next] + city_distances[tale][tale_next] > city_distances[head][tale] + city_distances[head_next][tale_next]:                   
                    # headは触らない    
                    path[head_idx+1:tale_idx+1] = reversed(path[head_idx+1:tale_idx+1])
                    
                    better = True # 繋ぎ変えたらbetterをTrueにする # ここの改善も、一番改善して距離が大きく変わるものを優先的にほどく？(でも難しい)      
                    assert len(set(path)) == length - 1 
                    #break
            #tsp_for6_2.pyではここを改造して(breakを消して)探索範囲を広げました。(while条件betterが実質あまり関係ない)    
 
                   
    for src in range(len(path)-1):
        opt2_total += city_distances[path[src]][path[src+1]]
            
    return path,opt2_total 
    
   # python3 TSP2.py inputfile outputfile
import sys
args = sys.argv
cities = read_input(args[1])
min_distances_dict  = make_min_distance_dict(cities) 


greedy(min_distances_dict,args[2])
#print(math.sqrt(4))


### No.6

### start = 1373固定で3つ目の3-optのfor文で一度見つかったらbreakする方式 : best_total = 40987.614731676484 output_6_1.csv
