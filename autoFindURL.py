import requests
from bs4 import BeautifulSoup
from time import sleep


url="https://poki.com/"
hreflist=[]

def href_extraction(url):
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        
        for link in soup.find_all('a', href=True):
           if '//' in link['href']:
                hreflist.append(link['href'])
           else:
                hreflist.append(url+link['href'])
    else:
        print(f"Failed to retrieve page. Status code: {response.status_code}")
        

    file_name = url.replace("/", "_")
    file_name = file_name.replace(":","_")
    file_name = file_name.replace(".","_")
    print(file_name)

    try:
        with open(file_name, 'w', encoding='utf-8') as file:
            for content_to_write in hreflist:
                if "=" in content_to_write:
                    file.write("\n\n\n\n")
                    file.write(content_to_write+"\n")
                    file.write("\n\n\n\n")
                else:
                    file.write(content_to_write+"\n")
        print(f"File '{file_name}' created successfully.")
    except IOError as e:
        print(f"Error creating file: {e}")

href_extraction(url);
new_data = hreflist.copy()
matched = [word for word in new_data if word.startswith("//")]


for item in new_data:
    if item in matched:
        continue
    hreflist=[]
    href_extraction(item);
    print(item)
    print("hreflist"+str(len(hreflist)))
    print("naw_data"+str(len(new_data)))
