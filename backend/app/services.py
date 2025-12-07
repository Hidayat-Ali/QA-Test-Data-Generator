from faker import Faker # type: ignore
from typing import List,Union
from .schemas import UserRecord, OrderRecord
fake = Faker()


def generate_user_records(count: int) ->List[UserRecord]:
    """
    The function `generate_user_records` creates a specified number of user records with unique IDs,
    names, and emails.
    
    :param count: The `count` parameter in the `generate_user_records` function specifies the number of
    user records that will be generated. This parameter determines how many user records will be created
    with unique IDs, names, and email addresses
    :type count: int
    :return: A list of user records is being returned. Each user record is a dictionary containing keys
    "id", "name", and "email". The "id" is a unique identifier starting from 1, "name" is a randomly
    generated name, and "email" is a randomly generated email address.
    """
    users: List[UserRecord] = []
    for i in range(1,count+1):
        users.append(
        UserRecord(
            id =i,
            name=fake.name(),
            email=fake.email()
        )
        )
          
    return users

def generate_user_orders(count: int) ->List[OrderRecord] :
    """
    The function generates a specified number of user orders with random user IDs, product names, and
    amounts.
    
    :param count: The `count` parameter in the `generate_user_orders` function represents the number of
    user orders that you want to generate. This function will create a list of user orders with random
    data for the specified count
    :type count: int
    :return: A list of `OrderRecord` objects is being returned. Each `OrderRecord` object contains an
    `id`, `user_id` and `amount` attribute generated using Faker library functions.
    """
    orders = []
    for i in range(1,count+1):
        orders.append(
            OrderRecord(
                id=i,
                user_id=fake.random_int(min=1, max=1000),
                amount=round(fake.random_number(digits=5, fix_len=False) / 100, 2)
            )
        )
        
    return orders

def generate_requests(dataset_type: str, count: int) -> Union[List[UserRecord],List[OrderRecord]]:
    """
    The function `generate_requests` generates either user records or order records based on the
    specified dataset type.
    
    :param dataset_type: The `dataset_type` parameter in the `generate_requests` function specifies the
    type of dataset to generate. It can have two possible values: 'user' or 'order'. Depending on the
    value provided, the function will either generate a list of `UserRecord` objects or a list of `Order
    :type dataset_type: str
    :param count: The `count` parameter specifies the number of records to generate for the specified
    dataset type
    :type count: int
    :return: The function `generate_requests` returns a list of either `UserRecord` objects or
    `OrderRecord` objects based on the `dataset_type` provided as input. If `dataset_type` is 'user', it
    calls the function `generate_user_records(count)` to generate a list of `UserRecord` objects. If
    `dataset_type` is 'order', it calls the function `generate_user_orders
    """
    if dataset_type == 'user':
        return generate_user_records(count)
    elif dataset_type == 'order':
        return generate_user_orders(count)
    else:
        raise ValueError("Invalid dataset type. Must be 'user' or 'order'.")
