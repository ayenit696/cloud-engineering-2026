servers = ["Web-01", "Web-02", "Database-01"]
cpu_usage = [45, 92, 65]

print("==== SERVER MONITOR ====")

for i in range(len(servers)):
    print("\nServer:", servers[i])
    print("CPU Usage:", cpu_usage[i], "%")

    if cpu_usage[i] > 80:
        print("Status: WARNING - High CPU usage")
    else:
        print("Status: Healthy")