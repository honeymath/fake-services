FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 拷贝依赖文件并安装
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# 拷贝应用文件
COPY fake_sd.py ./

# 启动服务
CMD ["python", "fake_sd.py"]
