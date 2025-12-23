

def parse_line(line: str)-> dict:
    temp_list = line.split(' ')
    temp_list[0] = temp_list[0][1:-1]
    temp_list[1] = temp_list[1].split('=')[1]
    temp_list[2] = temp_list[2].split('=')[1]
    ret = {
        "level": temp_list[0],
        "cpu": temp_list[1],
        "mem": temp_list[2]
    }
    return ret

def load_records(path: str) -> list[dict]:
    ret = []
    with open(path) as openFile:
        log_lines = openFile.readlines()
        ret = [parse_line(line) for line in log_lines if line.strip()]
    return ret

def summarize(record: list[dict]) -> dict:
    ret = {
        "avg_cpu" : 0.0,
        "avg_mem" : 0.0,
        "warn" : 0,
        "info" : 0,
        "error" : 0
    }
    total = len(record)
    
    if total == 0:
        return ret
    
    avg_cpu = 0
    avg_mem = 0
    lv_count = {"WARN": 0, "INFO": 0, "ERROR": 0}
    for i in record:
        avg_cpu += int(i["cpu"])
        avg_mem += int(i["mem"])
        level = str(i["level"])
        if level not in lv_count:
            lv_count[level] = 0
        lv_count[level] += 1
    
    ret["avg_cpu"] = avg_cpu / total
    ret["avg_mem"] = avg_mem / total
    ret["warn"] = lv_count["WARN"]
    ret["info"] = lv_count["INFO"]
    ret["error"] = lv_count["ERROR"]
    return ret

def main():
    path = "test.log"
    try:
        records = load_records(path)
        stats = summarize(records)
        print(stats)
    except Exception as e:
        print(e)


main()