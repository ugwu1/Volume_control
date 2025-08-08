from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_mysqldb import MySQL

app = Flask(__name__)

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'flask_crud_db'

mysql = MySQL(app)


@app.route('/')
def dashboard():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM kitchen_utensils")
    utensils = cursor.fetchall()
    cursor.close()
    return render_template('dashboard.html', utensils=utensils)

@app.route('/create')
def create_page():
    return render_template('create.html')


@app.route('/add', methods=['POST'])
def add_utensil():
    if request.method == "POST":
        Item_name = request.form['Item_name']
        Material = request.form['Material']
        Quantity = request.form['Quantity']
        Sales_price = request.form['Sales_price']
        Purchase_price = request.form['Purchase_price']

        cursor = mysql.connection.cursor()
        cursor.execute("INSERT INTO kitchen_utensils (Item_name, Material, Quantity, Sales_price, Purchase_price) VALUES (%s, %s, %s, %s, %s)",
                       (Item_name, Material, Quantity, Sales_price, Purchase_price))
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('dashboard'))


@app.route('/update/<int:id>', methods=['PUT', 'PATCH'])
def update_utensil(id):
    data = request.get_json()

    Item_name = data.get('Item_name')
    Material = data.get('Material')
    Quantity = data.get('Quantity')
    Sales_price = data.get('Sales_price')
    Purchase_price = data.get('Purchase_price')

    query = "UPDATE kitchen_utensils SET"
    fields = []
    values = []

    if Item_name:
        fields.append(" Item_name = %s")
        values.append(Item_name)
    if Material:
        fields.append(" Material = %s")
        values.append(Material)
    if Quantity:
        fields.append(" Quantity = %s")
        values.append(Quantity)
    if Sales_price:
        fields.append(" Sale = %s")
        values.append(Sales_price)
    if Purchase_price:
        fields.append(" Purchase = %s")
        values.append(Purchase_price)

    if not fields:
        return jsonify({"message": "No valid fields to update"}), 400

    query += ",".join(fields) + " WHERE id = %s"
    values.append(id)

    try:
        cursor = mysql.connection.cursor()
        cursor.execute(query, values)
        mysql.connection.commit()
        cursor.close()
        return jsonify({"message": "Utensil updated successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
