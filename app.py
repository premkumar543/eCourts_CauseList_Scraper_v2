from flask import Flask, render_template, request, send_file, jsonify
import os
import tempfile
import zipfile
from scraper import fetch_cause_list  # ✅ Updated import

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/download', methods=['POST'])
def download():
    try:
        # Get user input from form
        source = request.form.get('source', '')
        state = request.form.get('state', '')
        district = request.form.get('district', '')
        complex_name = request.form.get('complex', '')
        court_name = request.form.get('court_name', '')
        date = request.form.get('date', '')

        # Validation
        if not complex_name or not date:
            return jsonify({"error": "Date and Court Complex are required"}), 400

        # Temporary download directory
        download_dir = tempfile.mkdtemp()

        # Fetch PDFs
        pdf_files = fetch_cause_list(source, state, district, complex_name, court_name, date, download_dir)

        if not pdf_files:
            return jsonify({"error": "No PDFs found for given input"}), 404

        # Create a ZIP file of all PDFs
        zip_path = os.path.join(download_dir, "cause_lists.zip")
        with zipfile.ZipFile(zip_path, 'w') as zipf:
            for pdf in pdf_files:
                zipf.write(pdf, os.path.basename(pdf))

        return send_file(zip_path, as_attachment=True)

    except Exception as e:
        print(f"❌ Error in /download: {e}")
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
