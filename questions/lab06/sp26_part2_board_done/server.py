def generate(data):
    data['params']['problem'] = 'board_done'
    data['params']['numTests'] = 6

    data['params']['evilTests'] = True
    data['params']['regular_weight'] = 70

    data['params']['correct'] = [
        '0 ',  # test0
        '0 ',  # test1
        '1 ',  # test2
        '1 ',  # test3
        '1 ',  # test4
        '1 ',  # test5
    ]

    data['params']['test0'] = '1 if board is all zeros, 0 otherwise'
    return data
