from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

# Connect to PostgreSQL
conn = psycopg2.connect(
    database="census_db",
    user="postgres",
    password="jaipg",
    host="localhost",
    port="5433"
)

@app.route('/top-districts', methods=['GET'])
def top_districts():
    cur = conn.cursor()

    query = """
    SELECT district_name,
           (literate * 100.0 / population) AS literacy_rate
    FROM census
    ORDER BY literacy_rate DESC
    LIMIT 10;
    """

    cur.execute(query)
    rows = cur.fetchall()

    result = []
    for row in rows:
        result.append({
            "district": row[0],
            "literacy_rate": float(row[1])
        })

    cur.close()
    return jsonify(result)

@app.route('/state-population')
def state_population():
    cur = conn.cursor()
    cur.execute("""
        SELECT state_name, SUM(population)
        FROM census
        GROUP BY state_name
        ORDER BY SUM(population) DESC;
    """)
    data = cur.fetchall()
    cur.close()

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)