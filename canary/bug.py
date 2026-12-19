def collect(item, bucket=[]):
    bucket.append(item)
    return bucket


def ratio(total, count):
    return total / count


print(collect(1))
print(collect(2))





