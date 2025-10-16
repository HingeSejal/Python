#lex_auth_01269438070259712046

def count_names(name_list):
    count1=0
    count2=0
    for pattern in name_list:
        if 'at' in pattern:
             count2+=1
        if len(pattern)==3 and pattern.endswith('at'):
             count1+=1
    print("_at -> ",count1)
    print("%at% -> ",count2)

name_list=["Hat","Cat","rabbit","matter"]
count_names(name_list)