import secrets, logging

def setup_logger():
    logger = logging.getLogger("otp_logger")
    logger.setLevel(logging.DEBUG)

    log_format = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(log_format)

    file_handler = logging.FileHandler("otp_logs.txt", mode='a')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(log_format)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

logger = setup_logger()

def generate_otp():
    otp = secrets.randbelow(10000) # this will actually generate 1/2/3 digits number too
    otp_str = f"{otp:04d}" # 4 width padding with zeros and data type as integer
    logger.info(f"OTP Generated {otp_str}.")    
    return otp_str

PASSWORD = secrets.token_hex(16)
SUCCESS_FLAG = False

def update_password(password):
    PASSWORD = password
    SUCCESS_FLAG = True
    return SUCCESS_FLAG