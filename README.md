สำหรับโปรเจค **"เว็ปแอพตรวจ Grammar"** นี้ ถือเป็นการผสมผสานเทคโนโลยีด้าน Web Development และ Natural Language Processing (NLP) เข้าด้วยกันครับ โดยมีรายละเอียดเครื่องมือและภาษาที่ใช้ดังนี้:

---

### 1. ภาษาหลักที่ใช้ (Programming Languages)
* **Python:** เป็นหัวใจหลักของระบบ ใช้สำหรับเขียน Logic การทำงานทั้งหมด ตั้งแต่การรับข้อความ การเรียกใช้ตัวตรวจคำผิด ไปจนถึงการประมวลผลข้อมูล
* **SQL (ผ่าน Python):** (ถ้ามีการขยายระบบในอนาคต) ใช้สำหรับจัดการฐานข้อมูล แต่ในตัว Code ปัจจุบันเน้นการทำงานแบบ Real-time Scripting
* **CSS (Cascading Style Sheets):** ใช้สำหรับการตกแต่งหน้าตาเว็บ (Custom Theme) โดยเราใช้วิธีฉีดโค้ด CSS เข้าไปใน Streamlit เพื่อเปลี่ยนธีมให้เป็นสี "ดำ-ทอง" ตามสไตล์ที่คุณต้องการ

---

### 2. Frameworks & Libraries (เครื่องมือเสริม)
* **Streamlit:** เป็น Framework ที่ช่วยให้เราสร้าง Web Application จากภาษา Python ได้อย่างรวดเร็ว โดยไม่ต้องมีความรู้เรื่อง Web Server เชิงลึก
* **language-tool-python:** เป็น Library ที่ทำหน้าที่เป็นตัวกลาง (Wrapper) เพื่อติดต่อกับระบบ LanguageTool เพื่อวิเคราะห์ไวยากรณ์และการสะกดคำ
* **Java Runtime Environment (JRE):** เป็นเครื่องมือสำคัญที่รันอยู่เบื้องหลัง เพราะ Engine ของ LanguageTool ถูกพัฒนาด้วย Java ระบบจึงจำเป็นต้องมี Java เพื่อประมวลผลอัลกอริทึมการตรวจคำผิด

---

### 3. เครื่องมือในการพัฒนา (Development Tools)
* **VS Code (Visual Studio Code):** โปรแกรมแก้ไขข้อความ (Code Editor) ยอดนิยมที่ใช้ในการเขียนและทดสอบโค้ด
* **Terminal / Command Prompt:** ใช้สำหรับรันคำสั่งติดตั้ง Library และสั่งรันเซิร์ฟเวอร์ Streamlit
* **Pip:** เครื่องมือจัดการแพ็คเกจ (Package Manager) ของ Python ที่ใช้ติดตั้ง Library ต่างๆ เช่น `pip install streamlit`

---

### สรุปความสัมพันธ์ของระบบ (System Architecture)

เพื่อให้เข้าใจภาพรวมมากขึ้น ระบบทำงานตามลำดับดังนี้:
1. **Frontend:** ผู้ใช้กรอกข้อความผ่านหน้าเว็บที่สร้างด้วย **Streamlit**
2. **Backend:** **Python** รับข้อความนั้นมาแล้วส่งต่อไปยัง **language-tool-python**
3. **Engine:** Library จะเรียกใช้งาน **Java** เพื่อประมวลผลเช็ค Grammar ตามกฎ (Rules)
4. **Response:** ระบบส่งผลลัพธ์กลับมาแสดงผลบนหน้าจอด้วยการตกแต่งจาก **CSS**

รันโปรเจค ด้วยคำสั่ง:

Bash
streamlit run app.py
