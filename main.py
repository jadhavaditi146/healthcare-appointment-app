
from flask import Flask, render_template, request, redirect, url_for, jsonify
import mysql.connector
from datetime import datetime, timedelta
import re
import requests
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

CONDITIONS_DIET = {
    "diabetes": {"tips": "🍎 High-fiber foods, whole grains, leafy greens, lean proteins, avoid sugar.", "query": "diabetes diet"},
    "pcos": {"tips": "🥦 Avoid processed sugar, include protein and fiber, anti-inflammatory foods like berries, nuts, greens.", "query": "PCOS diet"},
    "weight loss": {"tips": "🥗 Fruits, veggies, lean protein, avoid junk food, hydrate well.", "query": "weight loss diet"},
    "weight gain": {"tips": "🍞 Protein-rich foods, healthy fats, frequent calorie-dense meals.", "query": "weight gain diet"},
    "high bp": {"tips": "🥬 Reduce salt, eat potassium-rich foods like bananas and greens, exercise regularly.", "query": "high blood pressure diet"},
    "cholesterol": {"tips": "🥑 Avoid fried foods, eat fiber-rich oats, avocado, nuts, healthy oils.", "query": "cholesterol diet"},
    "anemia": {"tips": "🍖 Iron-rich foods like spinach, legumes, red meat, pair with vitamin C.", "query": "anemia diet"},
    "thyroid": {"tips": "🥬 Iodine-rich foods if needed, avoid highly processed foods, balanced protein & fiber diet.", "query": "thyroid diet"},
    "kidney": {"tips": "💧 Reduce salt, moderate protein, stay hydrated, avoid processed food.", "query": "kidney diet"},
    "heart": {"tips": "❤️ Increase fruits, vegetables, whole grains, reduce saturated fats and sugar.", "query": "heart healthy diet"},
    "fever": {"tips": "🌡️ Stay hydrated, eat light foods like soups and fruits, avoid oily/heavy meals, get enough rest.", "query": "fever diet"},
    "cold": {"tips": "❄️ Warm fluids, soups, ginger tea, vitamin C-rich fruits, light meals, rest well.", "query": "cold diet"},
    "migraine": {"tips": "🧠 Stay hydrated, avoid triggers like chocolate/caffeine, eat magnesium-rich foods like nuts and leafy greens.", "query": "migraine diet"},
    "stomach upset": {"tips": "🥣 Eat bland foods like rice, toast, bananas; avoid spicy/fatty foods, drink water.", "query": "stomach upset diet"},
    "acidity": {"tips": "🥛 Avoid spicy and fried foods, eat small frequent meals, include oatmeal and bananas.", "query": "acidity diet"},
    "constipation": {"tips": "🌾 High-fiber foods like whole grains, fruits, vegetables; drink plenty of water.", "query": "constipation diet"},
    "diarrhea": {"tips": "🥣 Eat bananas, rice, toast, yogurt; avoid oily, spicy, and sugary foods.", "query": "diarrhea diet"},
    "gout": {"tips": "🍒 Avoid red meat, alcohol, sugary drinks; eat cherries, low-fat dairy, and vegetables.", "query": "gout diet"},
    "osteoporosis": {"tips": "🥛 Include calcium-rich foods like milk, cheese, yogurt; vitamin D sources; weight-bearing exercises.", "query": "osteoporosis diet"},
    "liver": {"tips": "🥬 Avoid alcohol, fried and processed foods; eat fruits, vegetables, whole grains; stay hydrated.", "query": "liver diet"},
    "pregnancy": {"tips": "🥗 Balanced diet with fruits, vegetables, whole grains, protein, iron, calcium, folic acid.", "query": "pregnancy diet"},
    "breastfeeding": {"tips": "🥛 Nutritious foods, adequate protein, calcium, hydration; avoid alcohol and excess caffeine.", "query": "breastfeeding diet"},
    "diabetic neuropathy": {"tips": "🍎 Low-sugar, high-fiber foods; lean proteins; avoid alcohol; maintain blood sugar levels.", "query": "diabetic neuropathy diet"},
    "eczema": {"tips": "🥑 Anti-inflammatory foods, omega-3 rich fish, avoid processed foods and allergens.", "query": "eczema diet"},
    "psoriasis": {"tips": "🥗 Include fruits, vegetables, fatty fish; avoid alcohol, processed foods, and sugary snacks.", "query": "psoriasis diet"},
    "asthma": {"tips": "🍌 Eat fruits and vegetables, omega-3 rich foods; avoid processed foods and allergens.", "query": "asthma diet"},
    "ibs": {"tips": "🥣 Eat fiber-rich foods gradually, avoid trigger foods like beans, cabbage, caffeine; hydrate well.", "query": "IBS diet"},
    "ulcer": {"tips": "🥛 Eat small frequent meals, avoid spicy, acidic, and fried foods; include bananas, oatmeal.", "query": "ulcer diet"},
    "depression": {"tips": "🍓 Include omega-3 fatty acids, whole grains, lean protein, leafy greens; limit processed sugar.", "query": "depression diet"},
    "anxiety": {"tips": "🥦 Eat magnesium-rich foods like spinach, nuts; maintain balanced meals, hydrate, avoid caffeine.", "query": "anxiety diet"},
    "acne": {"tips": "🍓 Eat fruits, vegetables, whole grains, lean protein; avoid excessive dairy and sugary foods.", "query": "acne diet"},
    "hairfall": {"tips": "🥚 Protein-rich foods, iron, zinc, biotin sources like eggs, nuts, leafy greens.", "query": "hair fall diet"},
    "dandruff": {"tips": "🥑 Omega-3 rich foods, vitamin B, hydration; avoid excess sugar and junk foods.", "query": "dandruff diet"},
    "dry skin": {"tips": "🥥 Healthy fats like nuts, seeds, avocado; hydrate well; vitamin E rich foods.", "query": "dry skin diet"},
    "eczema skin": {"tips": "🥦 Anti-inflammatory foods, fatty fish, avoid processed and allergenic foods.", "query": "eczema diet"},
    "psoriasis skin": {"tips": "🥗 Omega-3 rich foods, fruits, vegetables; avoid alcohol, processed foods, and sugar.", "query": "psoriasis diet"},
    "oily skin": {"tips": "🥬 Include fiber-rich foods, stay hydrated; avoid fried and sugary foods.", "query": "oily skin diet"},
    "premature graying": {"tips": "🥚 Protein-rich foods, vitamin B12, iron, copper sources; avoid stress and smoking.", "query": "premature graying diet"},
    "brittle nails": {"tips": "🥜 Biotin, protein, iron, zinc rich foods; hydrate well.", "query": "brittle nails diet"}
}

CONDITIONS_DIET["pcod"] = {"alias": "pcos"}


tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-small")


def get_youtube_videos(query, max_results=3):
    url = (
        f"https://www.googleapis.com/youtube/v3/search"
        f"?part=snippet&q={query}+health&maxResults={max_results}"
        f"&type=video&key={YOUTUBE_API_KEY}"
    )
    response = requests.get(url)
    data = response.json()

    videos_html = ""
    if "items" in data:
        for item in data["items"]:
            title = item["snippet"]["title"]
            video_id = item["id"]["videoId"]
            link = f"https://www.youtube.com/watch?v={video_id}"
            videos_html += f"• <a href='{link}' target='_blank'>{title}</a><br>"
    else:
        videos_html = "❌ No related videos found."

    return videos_html

def get_condition_from_input(user_input):
    user_input = user_input.lower()
    for condition, value in CONDITIONS_DIET.items():
        if "alias" in value and user_input == value["alias"]:
            return condition
        if user_input == condition:
            return condition
        if re.search(r'\b' + re.escape(condition) + r'\b', user_input):
            return condition
    return None

def generate_fallback_response(user_input):
    prompt = f"The user has the health issue '{user_input}'. Provide 2-3 concise diet tips in bullet points. End with: Not medical advice; consult a doctor."
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=60)
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return text


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").lower()
    condition = get_condition_from_input(user_message)

    if condition:
        tips = CONDITIONS_DIET.get(condition, {}).get("tips", "❌ No diet tips found for this condition.")


        # ✅ YouTube videos (Real Titles)
        videos_html = get_youtube_videos(condition)

        bot_reply = f"""
<b>Diet Tips:</b><br>{tips}<br><br>
<b>Videos:</b><br>{videos_html}<br>
<i>⚠️ This is not medical advice. Please consult a doctor.</i>
"""
    else:
        bot_reply = "❌ No helpful tips available for this condition. Please consult a doctor."

    return jsonify({"reply": bot_reply})


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="doctor_appointment"
    )

@app.route('/')
def home():
    return render_template('homepage.html')

@app.route('/book', methods=['GET', 'POST'])
def book():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, name, specialization FROM doctors")
    doctors = cursor.fetchall()

    if request.method == 'POST':
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        age = request.form.get('age')
        doctor_id = request.form.get('doctor_id')
        appointment_date = request.form.get('appointment_date')
        appointment_time = request.form.get('appointment_time')
        message = request.form.get('message')
        booking_time = datetime.now()

        if appointment_time and len(appointment_time) == 5:
            appointment_time += ":00"

        sql = """
        INSERT INTO appointments (full_name, email, phone, age, doctor_id, appointment_date, appointment_time, message, booking_time)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (full_name, email, phone, age, doctor_id, appointment_date, appointment_time, message, booking_time))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('confirmation'))

    cursor.close()
    conn.close()
    return render_template('Book.html', doctors=doctors)

@app.route('/confirmation')
def confirmation():
    return "<h2>✅ Your appointment has been booked successfully!</h2><p>We will contact you shortly to confirm.</p>"

@app.route('/my-appointments', methods=['GET', 'POST'])
def my_appointments():
    appointments = []
    user_identifier = None
    if request.method == 'POST':
        user_identifier = request.form.get('user_identifier')
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT a.id, a.full_name, a.email, a.phone, a.age, a.appointment_date, a.appointment_time,
                   a.status, d.name AS doctor_name, d.specialization AS doctor_specialization
            FROM appointments a
            JOIN doctors d ON a.doctor_id = d.id
            WHERE a.email = %s OR a.phone = %s
            ORDER BY a.appointment_date DESC, a.appointment_time DESC
        """
        cursor.execute(query, (user_identifier, user_identifier))
        appointments = cursor.fetchall()
        cursor.close()
        conn.close()
    return render_template('MyAppointments.html', appointments=appointments, user_identifier=user_identifier)

@app.route('/about')
def about():
    return render_template('About.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        subject = request.form.get('subject')
        message = request.form.get('message')

        conn = get_db_connection()
        cursor = conn.cursor()
        sql = "INSERT INTO contacts (name, email, phone, subject, message) VALUES (%s,%s,%s,%s,%s)"
        cursor.execute(sql, (name, email, phone, subject, message))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('contact_success'))

    return render_template('Contacts.html')

@app.route('/contact-success')
def contact_success():
    return "<h2>✅ Thank you for reaching out! We'll get back to you soon.</h2>"

@app.route('/doctors')
def doctors_list():
    return render_template('Doctors.html')

# -----------------------------
# 8️⃣ Run the app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)

