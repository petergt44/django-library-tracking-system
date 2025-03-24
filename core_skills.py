import random


def generate_random_list():

    # Create a list of 10 random numbers between 1 and 20.
    rand_list = [random.randint(1, 20) for _ in range(10)]

    # Filter Numbers Below 10 (List Comprehension)
    list_comprehension_below_10 = [number for number in rand_list if number < 10]

    # Filter Numbers Below 10 (Using filter)
    list_comprehension_below_10 = list(filter(lambda x: x < 10, rand_list))

if __name__ == "__main__":
    generate_random_list()