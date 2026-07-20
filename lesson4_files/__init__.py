with open('greeting.txt','w',encoding='utf-8') as file:
    file.write('hello, automated test!\n')
    file.write('second line')


def log_test_result(test_name, status):
    with open('test_run.log','a',encoding='utf-8') as log_file:
        log_file.write(f'{test_name}:{status}\n')
log_test_result('test_login','passed')
log_test_result('test_registration','failed')
log_test_result('test_logout','passed')