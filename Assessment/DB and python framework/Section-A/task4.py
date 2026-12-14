class DiskWriteError(Exception):
    pass
def write_order_log(order_details):
    file = None
    try:
        file = open("orders_log.txt", "a")
        file.write(order_details + "\n")
        file.flush()

        print("Order log written successfully")
    except OSError as e:
        raise DiskWriteError(
            f"Failed to write order log: {e}"
        ) from e
    finally:
        if file is not None:
            file.close()
        print("File operation completed")