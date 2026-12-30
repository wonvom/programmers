def solution(id_list, report, k):  # 세 가지 값을 받음
    reporters = {}                          
    for user in id_list:                    
        reporters[user] = set()             

    for record in report:
        sender, target = record.split()
        reporters[target].add(sender)
    mail_count = {}
    for user in id_list:
        mail_count[user] = 0
    for target in id_list:
        if len(reporters[target]) >= k:
            for sender in reporters[target]:
                mail_count[sender] += 1
    answer = []
    for user in id_list:
        answer.append(mail_count[user])
    return answer