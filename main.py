import requests

def checkSmartContractOnTronNetwork():

    url = "https://eth.nownodes.io/ff14deef-14e0-412f-9873-86679e122056"
    headers = {
        "accept": "application/json",
        # Add any additional headers here if needed (the original curl had an empty --header line)
    }
    data =  {"jsonrpc": "2.0", "method": "eth_getCode", "params": ["0xD2e28229F6f2c235e57De2EbC727025A1D0530FB", "latest"],
         "id": 1}
#0xA69babEF1cA67A37Ffaf7a485DfFF3382056e78C


    response = requests.post(url, json=data, headers=headers)

    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())
    # Check response.json()['error']
    if len(response.json()) > 0:
        print("It is a Smart Contract")
    else:
        print("It's Not a Smart Contract")


def checkSmartContractOnEthNetwork():
  pass



def main():
    checkSmartContractOnTronNetwork()
    checkSmartContractOnEthNetwork()



if __name__ == "__main__":
    main()