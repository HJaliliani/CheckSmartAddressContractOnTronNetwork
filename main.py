import requests

def checkSmartContractOnTronNetwork():
    url = "https://api.trongrid.io/wallet/getcontractinfo"
    headers = {
        "accept": "application/json",
        # Add any additional headers here if needed (the original curl had an empty --header line)
    }
    data = {
        "value": "TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t", #TDe5aJyJmtJdon9nNRbX1itnftt6LQLUwU
        "visible": True
    }
    response = requests.post(url, json=data, headers=headers)

    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())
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