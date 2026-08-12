def solve():
    s = input("Enter any word :")
    st = []
    
    for c in s:
        if c in "({[":
            st.append(c)
        else:
            if not st:
                print("false")
                return
            x = st.pop()
            if (c == ")" and x != "(") or (c == "}" and x != "{") or (c == "]" and x != "["):
                print("false")
                return
    
    print("true" if not st else "false")


solve()