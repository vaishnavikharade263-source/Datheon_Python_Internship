import os
import shutil
folder=r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder"
folders={"zip":"archive","html":"codes","java":"codes","py":"codes","accdb":"document","xlsx":"document","pdf":"document","pptx":"document","txt":"document","docx":"document",
      "bmp":"image","jxr":"image","jpg":"image","png":"image","tif":"image","webp":"image"}
os.makedirs(r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder\document",exist_ok=True)
os.makedirs(r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder\archive",exist_ok=True)
os.makedirs(r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder\codes",exist_ok=True)
os.makedirs(r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder\image",exist_ok=True)
os.makedirs(r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder\others",exist_ok=True)
for item in os.scandir(folder):
    if item.is_file():
        print(item.name)
        temp = item.name
        if "." in temp:
            pos = temp.rfind(".")
            ext = temp[pos+1:].lower()
            print(ext)
            if ext in folders:
                print(folders[ext])
                source=r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder"+"\\"+item.name
                destination=r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder"+"\\"+folders[ext]+"\\"+item.name
                shutil.move(source,destination)
            else:
                print("others")
                source=r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder"+"\\"+item.name
                destination=r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder\others"+"\\"+item.name
                shutil.move(source,destination)
        else:
            print("others")
            source=r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder"+"\\"+item.name
            destination=r"C:\Users\Vaishnavi Kharade\OneDrive\Desktop\Vaishnavi(Crimson queen)\Codes\New folder\others"+"\\"+item.name
            shutil.move(source,destination)
        