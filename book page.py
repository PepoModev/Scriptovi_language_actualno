def find_pages(K):
    digits = 1       
    start = 1       

    while True:
        end = 10**digits - 1
        count = end - start + 1     
        needed = count * digits     

        if K > needed:
            K -= needed
            digits += 1
            start = end + 1
        else:
            extra_pages = K // digits
            return start + extra_pages - 1


K = int(input("Enter:"))
print(find_pages(K))