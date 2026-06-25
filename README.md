# step-week6
## Objective:
### Solve TSP problem !!
## Flow:  
- ### Challenge 6 (tsp_challenge6.py) : greedy -> 2-opt -> 3-opt 
    - In tsp_challenge6.py, the selected path is optimized using nearly exhaustive 2-opt and 3-opt searches.

- ### Challenge 7 (tsp_challenge7.py) : greedy -> 2-opt -> 3-opt 
    - In tsp_challenge7.py, 2-opt is fully applied, but 3-opt is restricted to reduce the computation time.

    - 3-opt stops when it finished repeating the search for 1 million times.
## Functions:
- ### make_distances_sorted_dict(cities) : 
    - Take cities, which was made in read_input(), as an argument.   

    - Return city_distances, which stores distances between cities. city_distances = {..., city : {city1:dist1, city2:dist2, ... }, ...}, and this is sorted in ascending order based on the contents (distance) of each dictionary.

    - In week5 homework, this function was named "make_min_city_dict". However, this name is so confusing that I changed this to "make_distances_sorted_dict". 

    - What the function does has not changed.
- ### greedy(city_distances) : Take city_distances, a cities' list made in make_distances_sorted_dict(), as an argument.
    - Take city_distances, a cities' list made in make_distances_sorted_dict(), and output file as arguments.

    - Return city path and the distance made with greedy method.

    - Almost same as homework5, but it contained functions other than greedy. Therefore, removed them from greedy().

- ### opt_2(city_distances,old_path) : 
    - Take city_distances, a cities' distance list made in make_distances_sorted_dict(), and old_path, a city path made in greedy(), as arguments.
    
    - Return path and total distance which were calculated by 2-opt method. 

    - Almost same as homework5, but deleted "break" that breaks the second loop so that larger scopes can be searched.

- ### opt_3(city_distances,old_path) (Challenge 6) :
    - Take city_distances, a cities' distance list made in make_distances_sorted_dict(), and old_path, a city path made in opt_2(), as arguments.

    - Return path and total distance which were calculated by 3-opt method. 

    - 3-opt has 8 types of ways of connecting as below.  
    ※ "tale" means "tail". 

    ![3-opt_figure](3-opt_figure.png)

    - Calculate the 8 distances, and choose the shortest way of connecting.

    ```python
    dist_list = [] # dist0 ~ 7を格納
                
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
                elif min_dist == dist4 :
                    #print("dist4")
                    head_next_to_middle_path = copy.copy(path[head_next_id:middle_id+1])
                    #print(f"head_next_to_middle_path:{head_next_to_middle_path}")
                    middle_next_to_tale_path = copy.copy(path[middle_next_id:tale_id+1])
                    #print(f"middle_next_to_tale_path:{middle_next_to_tale_path}")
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
    ``` 
- ### make_near_cities(city_distances) :
    - Take city_distances, which was made in make_distances_sorted_dict(), as an argument.

    - Return near_cities, which stores the 20 nearest cities for each city.  
    near_cities = {..., city : [city1,city2,...,city20], ...}, and this is sorted in ascending order based on the contents (distance) of each list. 

    ```python
    # near_citiesを作る {...,city:[city1,city2,...,city20],...}
    def make_near_cities(city_distances):
        SIZE = 20 # 固定じゃなくて割合にする？
        near_cities = {}
        for city in city_distances:
            near_cities[city] = list(city_distances[city])[:SIZE]
        return near_cities    
    ```
- ### near_opt_3(city_distances,old_path) (challenge 7) :
    - Almost same as 3_opt(), but since challenge7 has over 8000 cities, executing 3_opt() takes too long. To reduce the computation time, near_opt_3() limits the number of loops.

    - 'head' is selected randomly, 'middle' from near_cities[head], and 'tale' from near_cities[middle].

## What I found :
- By deleting 'break' in the second loop in opt_2, the search scope expands, and the opt2_total becomes smaller.
However, the final result (opt3_total) does not always become smaller. This is because results of 2-opt or 3-opt method depend on the order of the searching. When the result of opt_2() changes, the searching order in opt_3() changes.

- 'TIMES' in near_opt_3() is set to 1 million. However, when it is set to 4 million, the execution time was not too long.(About 15 minutes)
