# แบบฝึกหัดบทที่ 4: การออกแบบซอฟต์แวร์เครือข่าย
(Network Software Design)

## ผู้จัดทำ
- ชื่อ-นามสกุล: นางสาวสุรีรัตน์ เย็นจ่า
- รหัสนักศึกษา: 6814951029

---

## สารบัญ
1. [แบบฝึกหัดที่ 1: ระบบ Load Balancer](#แบบฝึกหัดที่-1-ระบบ-load-balancer)
2. [แบบฝึกหัดที่ 2: ระบบตรวจสอบสถานะเซิร์ฟเวอร์](#แบบฝึกหัดที่-2-ระบบตรวจสอบสถานะเซิร์ฟเวอร์)
3. [ภาพหน้าจอผลการทดลอง](#ภาพหน้าจอผลการทดลอง)

---

# แบบฝึกหัดที่ 1: ระบบ Load Balancer

## 1. วัตถุประสงค์
สร้างระบบเครือข่ายโดยใช้ Docker และ HAProxy เพื่อกระจายคำขอจากผู้ใช้งานไปยัง Backend Server จำนวน 2 เครื่อง ด้วยวิธี Round Robin

## 2. องค์ประกอบของระบบ
- **Client:** ผู้ใช้งานเข้าถึงระบบผ่านเว็บเบราว์เซอร์
- **Load Balancer (HAProxy):** รับคำขอจาก Client ที่พอร์ต `8080` และกระจายคำขอไปยัง Backend Server
- **Server 1:** ตอบกลับข้อความ `I'm Docker Server 1`
- **Server 2:** ตอบกลับข้อความ `I'm Docker Server 2`

## 3. โครงสร้างโปรเจกต์
ไฟล์ของแบบฝึกหัดนี้อยู่ในโฟลเดอร์ `exercise1-load-balancer/`

## 4. วิธีการรันระบบ
เปิด Terminal แล้วเข้าไปยังโฟลเดอร์ของแบบฝึกหัด

```bash
cd exercise1-load-balancer
docker compose up --build
```

เมื่อเริ่มระบบเรียบร้อยแล้ว เปิดเว็บเบราว์เซอร์ไปที่

```text
http://localhost:8080
```

## หมายเหตุการตั้งค่า HAProxy
ในไฟล์ `haproxy.cfg` ให้กำหนดชื่อ Backend ตามชื่อ Service ใน `docker-compose.yml` คือ `server1` และ `server2` ตัวอย่างเช่น

```text
backend servers
    balance roundrobin
    server server1 server1:9000 check
    server server2 server2:9000 check
```

## 5. วิธีทดสอบและผลที่คาดหวัง
ส่งคำขอหรือรีเฟรชหน้าเว็บหลายครั้ง ระบบควรส่งคำขอสลับไปยัง Backend Server ตามวิธี Round Robin โดยแสดงข้อความตอบกลับสลับกันระหว่าง

- `I'm Docker Server 1`
- `I'm Docker Server 2`

## 6. หลักการทำงาน
1. Client ส่งคำขอไปยัง `http://localhost:8080`
2. HAProxy รับคำขอและกระจายคำขอไปยัง Backend Server
3. Backend Server ประมวลผลและส่งข้อความตอบกลับไปยัง Client
4. HAProxy ใช้อัลกอริทึม Round Robin เพื่อกระจายคำขอสลับระหว่าง Server 1 และ Server 2

## 7. การหยุดระบบ
กด `Ctrl + C` ใน Terminal ที่กำลังรันระบบ หรือเปิด Terminal ในโฟลเดอร์แบบฝึกหัดแล้วใช้คำสั่ง

```bash
docker compose down
```

---

# แบบฝึกหัดที่ 2: ระบบตรวจสอบสถานะเซิร์ฟเวอร์

## 1. วัตถุประสงค์
สร้างระบบตรวจสอบสถานะการเชื่อมต่อของเซิร์ฟเวอร์เป้าหมาย และแสดงผลผ่านหน้าเว็บ โดยระบุสถานะเป็น `Online` หรือ `Offline`

## 2. องค์ประกอบของระบบ
- **Frontend Web Interface:** แสดงรายชื่อเซิร์ฟเวอร์และสถานะการเชื่อมต่อ
- **Backend Monitoring Service:** ตรวจสอบการเชื่อมต่อไปยังเซิร์ฟเวอร์เป้าหมาย
- **servers.json:** เก็บชื่อ Host และ Port ของเซิร์ฟเวอร์ที่ต้องการตรวจสอบ
- **Docker Compose:** ใช้จัดการคอนเทนเนอร์ของ Frontend และ Backend

## 3. โครงสร้างโปรเจกต์
ไฟล์ของแบบฝึกหัดนี้อยู่ในโฟลเดอร์ `exercise2-monitor/`

## 4. วิธีการรันระบบ
เปิด Terminal แล้วเข้าไปยังโฟลเดอร์ของแบบฝึกหัด

```bash
cd exercise2-monitor
docker compose up --build
```

เมื่อเริ่มระบบเรียบร้อยแล้ว เปิดเว็บเบราว์เซอร์ไปที่

```text
http://localhost:8080
```

## 5. วิธีทดสอบระบบ
1. ตรวจสอบหน้าเว็บว่ามีรายชื่อเซิร์ฟเวอร์และสถานะ `Online` หรือ `Offline` แสดงอยู่
2. แก้ไขรายการ Host หรือ Port ในไฟล์ `config/servers.json` ตามเซิร์ฟเวอร์ที่ต้องการตรวจสอบ
3. รีสตาร์ท Backend ด้วยคำสั่ง

```bash
docker compose restart backend
```

4. กลับไปที่ `http://localhost:8080` แล้วตรวจสอบสถานะที่แสดงบนหน้าเว็บ
5. สามารถจำลองกรณีเซิร์ฟเวอร์ไม่สามารถเชื่อมต่อได้ โดยกำหนด Host หรือ Port ที่ไม่ถูกต้องหรือไม่สามารถเข้าถึงได้ แล้วตรวจสอบว่าระบบแสดงสถานะ `Offline`

## 6. หลักการทำงาน
1. ผู้ใช้เปิดหน้าเว็บ Frontend
2. Frontend เรียก Backend API ที่ `http://backend:9500/status`
3. Backend อ่านรายชื่อและข้อมูล Host/Port จาก `config/servers.json`
4. Backend ทดลองเชื่อมต่อกับเซิร์ฟเวอร์แต่ละเครื่อง
5. Backend ส่งผลการตรวจสอบกลับเป็น JSON
6. Frontend นำผลมาแสดงบนหน้าเว็บเป็น `Online` หรือ `Offline`

## 7. การหยุดระบบ
กด `Ctrl + C` ใน Terminal ที่กำลังรันระบบ หรือเปิด Terminal ในโฟลเดอร์แบบฝึกหัดแล้วใช้คำสั่ง

```bash
docker compose down
```

---

# ภาพหน้าจอผลการทดลอง

ภาพหน้าจอที่ใช้ประกอบรายงานเก็บไว้ใน `docs/screenshots/`

## แบบฝึกหัดที่ 1: Load Balancer

### ผลการทดสอบ Server 1
![Load Balancer - Server 1](docs/screenshots/ex1-server1.png)

### ผลการทดสอบ Server 2
![Load Balancer - Server 2](docs/screenshots/ex1-server2.png)

## แบบฝึกหัดที่ 2: Server Monitoring

### ผลการทดสอบขณะเซิร์ฟเวอร์ Online
![Server Monitoring - Online](docs/screenshots/ex2-online.png)

### ผลการทดสอบขณะเซิร์ฟเวอร์ Offline
![Server Monitoring - Offline](docs/screenshots/ex2-offline.png)

---

## หมายเหตุ
- ต้องติดตั้ง Docker และ Docker Compose ก่อนเริ่มทดลอง
- หากใช้คำสั่ง `docker compose` ไม่ได้ ให้ตรวจสอบว่า Docker Desktop เปิดใช้งานอยู่ และสามารถใช้คำสั่ง `docker-compose` ตามเวอร์ชันที่ติดตั้งได้
- ควรตรวจสอบว่าไม่มีโปรแกรมอื่นใช้งานพอร์ต `8080` ก่อนเริ่มแต่ละแบบฝึกหัด
- ควรหยุดระบบของแบบฝึกหัดหนึ่งก่อนเริ่มอีกแบบฝึกหัด หากทั้งสองระบบใช้พอร์ต `8080` เหมือนกัน
