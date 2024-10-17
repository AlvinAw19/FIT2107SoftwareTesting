
def minimum(data):
    min = data[0]
    for i in range(1, len(data)):
        if data[i] < min:
            min = data[i]
        return min

def discount_value(member_status, cart_value):
    if (member_status == 'premium') and (cart_value >= 100):
        return 10
    else:
        return 5