import requests

def get_working_proxy(proxy_file="proxies.txt", test_url="https://httpbin.org/ip", timeout=5, log_callback=None):
    """
    Đọc proxy từ file, test và trả về proxy hoạt động.
    proxy_file: File chứa danh sách proxy (mỗi proxy trên 1 dòng, định dạng IP:Port).
    test_url: URL để test proxy.
    timeout: Thời gian chờ khi test proxy.
    log_callback: Hàm để log thông tin.
    """
    try:
        # Đọc danh sách proxy từ file
        with open(proxy_file, 'r', encoding='utf-8') as f:
            proxies = [line.strip() for line in f if line.strip()]
        
        if not proxies:
            if log_callback:
                log_callback("Error: No proxies found in file!")
            return None

        # Test từng proxy
        for proxy in proxies:
            proxy_dict = {
                'http': f'http://{proxy}',
                'https': f'http://{proxy}'
            }
            if log_callback:
                log_callback(f"Testing proxy: {proxy}")
            
            try:
                # Gửi request test qua proxy
                response = requests.get(test_url, proxies=proxy_dict, timeout=timeout, verify=False)
                if response.status_code == 200:
                    if log_callback:
                        log_callback(f"Proxy {proxy} is working!")
                    return proxy_dict
                else:
                    if log_callback:
                        log_callback(f"Proxy {proxy} failed with status: {response.status_code}")
            except requests.RequestException as e:
                if log_callback:
                    log_callback(f"Proxy {proxy} failed: {e}")
                continue
        
        if log_callback:
            log_callback("Error: No working proxy found!")
        return None
    
    except FileNotFoundError:
        if log_callback:
            log_callback(f"Error: Proxy file {proxy_file} not found!")
        return None
    except Exception as e:
        if log_callback:
            log_callback(f"Error while testing proxies: {e}")
        return None