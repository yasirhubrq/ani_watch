import ani_dw as ani
import webbrowser

print("select the following!")
inp = int(input("Enter 1 for latest and 2 for search:"))
if inp == 1:
    l_name,l_link= ani.latest()
    for i in range(len(l_name)):
        print(f"{i} = {l_name[i]}")
    sel_ani = int(input("Enter anime to select:"))
    ep_l = l_link[sel_ani]
elif inp == 2:
    se = str(input("Search:"))
    s_name,s_link = ani.search(se)
    for i in range(len(s_name)):
        print(f"{i} = {s_name[i]}")
    sel_ani = int(input("Enter anime to select:"))
    ep_l = s_link[sel_ani]
else:
    print("Invalid input")
ep_name,ep_link = ani.epis(ep_l)
for i in range(len(ep_name)):
    print(f"{i} = {ep_name[i]}")
eps = int(input("Enter episode number:"))
vid = ani.vid(ep_link[eps])
webbrowser.open(vid)
