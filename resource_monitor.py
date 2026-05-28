import time

def analyze_mem():
    '''Returns the next tuple (mem_total, mem_used, mem_available, mem_porc)'''
    mem_total = 0.0
    mem_available = 0.0
    
    with open('/proc/meminfo', 'r') as mem_file:
        for line in mem_file:
            if 'MemTotal:' in line:
                mem_total = float(line.split()[1]) / 2**20
            elif 'MemAvailable:' in line:
                mem_available = float(line.split()[1]) / 2**20
                
            # Si ya encontramos ambos, podemos dejar de leer el archivo
            if mem_total > 0 and mem_available > 0:
                break

    mem_used = mem_total - mem_available
    mem_porc = (mem_used / mem_total) * 100

    return (mem_total, mem_used, mem_available, mem_porc)

def read_cpu():
    with open('/proc/stat', 'r') as cpu_file:
        cpu_data = [int(x) for x in cpu_file.readline().split()[1:]]
        total_time = sum(cpu_data)  # Antes se llamaba 'time'
        idle = cpu_data[3]
        
        return (total_time, idle)

def analyze_cpu():
    (time_a, idle_a) = read_cpu()
    time.sleep(1)
    (time_b, idle_b) = read_cpu()

    time_dif = time_b - time_a
    idle_dif = idle_b - idle_a

    if time_dif == 0:
        return 0.0

    cpu_porc = (1 - idle_dif / time_dif) * 100
    return cpu_porc

if __name__ == '__main__':
    print("Iniciando monitor de recursos... Presioná Ctrl+C para salir.\n")
    while True:
        cpu = analyze_cpu()
        total, usado, disp, porc_mem = analyze_mem()
        
        print(f"CPU: {cpu:.1f}% | RAM: {porc_mem:.1f}% ({usado:.2f}GB / {total:.2f}GB)")