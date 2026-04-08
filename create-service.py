

def main():
    from os import access, W_OK

    has_permissions = access("/etc/systemd/system/", W_OK)

    if not has_permissions:
        print("Error: must run as root or sudo")
        return
    
    service_name = input("Name of the service: ")

    exec_start = input("Command to execute (paths must be absolute): ")
    run_as = input("User to run file as (default is root): ")
    if run_as =="": run_as == "root"

    unit_file = f"""[Unit]
Description=Unit created with a python script.

[Service]
ExecStart=/bin/bash -c \"sudo -u {run_as} {exec_start}\"
"""
    try:
        with open(f"/etc/systemd/system/{service_name}.service", "w") as file:
            file.write(unit_file)
    except Exception as e:
        print(e)
        print("Unexpected Error Occured While Writing Unit File")
    else:
        print("Unit created successfully. Remember to run \"systemctl daemon-reload\"")



if __name__=="__main__":
    main()
