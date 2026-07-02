from flask import Flask, jsonify, request, render_template
from config import get_connection
import oracledb

app = Flask(__name__)

# ---------- HOME ----------
@app.route('/')
def home():
    return render_template('index.html')


# ---------- 1️⃣ SELECT ALL EQUIPMENTS ----------
@app.route('/equipment', methods=['GET'])
def get_all_equipment():
    conn = cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Equipment_Master ORDER BY Equipment_ID")
        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()
        data = [dict(zip(columns, row)) for row in rows]
        print("✅ Data fetched:", data)
        return jsonify({"status": "success", "data": data})
    except Exception as e:
        print("❌ Error in /equipment:", e)
        return jsonify({"status": "error", "message": str(e)})
    finally:
        if cursor: cursor.close()
        if conn: conn.close()


# ---------- 2️⃣ INSERT NEW EQUIPMENT ----------
@app.route('/equipment/add', methods=['POST'])
def add_equipment():
    conn = cursor = None
    try:
        data = request.get_json()
        print("📥 Insert request:", data)
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO Equipment_Master 
        (Equipment_ID, Equipment_Name, Equipment_Type, Rental_Rate_Per_Day, Availability_Status, Supplier_ID, Purchase_Date)
        VALUES (:1, :2, :3, :4, :5, :6, TO_DATE(:7, 'YYYY-MM-DD'))
        """

        cursor.execute(query, (
            data['EQUIPMENT_ID'],
            data['EQUIPMENT_NAME'],
            data['EQUIPMENT_TYPE'],
            data['RENTAL_RATE_PER_DAY'],
            data['AVAILABILITY_STATUS'],
            data['SUPPLIER_ID'],
            data['PURCHASE_DATE']
        ))

        conn.commit()
        print("✅ Insert successful")
        return jsonify({"status": "success", "message": "Equipment added successfully!"})
    except Exception as e:
        print("❌ Insert error:", e)
        return jsonify({"status": "error", "message": str(e)})
    finally:
        if cursor: cursor.close()
        if conn: conn.close()


# ---------- 3️⃣ UPDATE EQUIPMENT STATUS ----------
@app.route('/equipment/update/<int:equip_id>', methods=['PUT'])
def update_equipment(equip_id):
    conn = cursor = None
    try:
        data = request.get_json()
        print("✏️ Update request:", equip_id, data)
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE Equipment_Master
        SET Availability_Status = :1
        WHERE Equipment_ID = :2
        """

        cursor.execute(query, (data['AVAILABILITY_STATUS'], equip_id))
        conn.commit()
        print("✅ Update successful")
        return jsonify({"status": "success", "message": "Availability updated successfully!"})
    except Exception as e:
        print("❌ Update error:", e)
        return jsonify({"status": "error", "message": str(e)})
    finally:
        if cursor: cursor.close()
        if conn: conn.close()


# ---------- 4️⃣ ORACLE TRIGGER (Create in SQL Developer) ----------
"""
CREATE OR REPLACE TRIGGER EQUIP_STATUS_TRG
AFTER UPDATE ON Equipment_Master
FOR EACH ROW
BEGIN
  DBMS_OUTPUT.PUT_LINE('Equipment ID ' || :NEW.Equipment_ID || ' status changed to ' || :NEW.Availability_Status);
END;
/
"""


if __name__ == '__main__':
    app.run(debug=True, port=5000)
