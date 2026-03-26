import requests

url = "https://cloudiq.apis.dell.com/cloudiq/rest/v1/ports/CKM00173500524__FCPORT__spb_fc5?access_token=d9868a99-4208-438f-8d5d-5f42350080ea"

payload={}
headers = {
  'Cookie': 'JSESSIONID=58F1C24C5786AA2E695CED171B0EFC56; __VCAP_ID__=a3ac744a-fa54-4777-57c9-dd4d; JSESSIONID=528864AA0FDE2AFCBB751BBDA1E0EDBE; __VCAP_ID__=6f4c5966-fc07-46e7-5e1f-de6c'
}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)