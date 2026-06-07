import socket

class NetStatus:
    @property
    def is_online(self):
        # 全球通用檢測地址 1.1.1.1 端口53
        test_addr = ("1.1.1.1", 53)
        timeout_sec = 2
        
        try:
            socket.create_connection(test_addr, timeout=timeout_sec)
            return True
        except:
            return False
net_tool = NetStatus()