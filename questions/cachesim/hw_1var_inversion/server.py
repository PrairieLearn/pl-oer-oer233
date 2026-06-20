from random import randint, seed
import tests.grade as grade

def generate(data):
    generator_seed = randint(0,10000000)
    data['params']['generator_seed'] = generator_seed

    grade.generate(data, use_cachesim = False)
