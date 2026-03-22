from flask import Flask, request, jsonify, send_from_directory
import urllib.request
import urllib.error
import json

app = Flask(__name__, static_folder='.')
SUPABASE_URL = 'https://nfxfswjsphbekwyrlmdf.supabase.co'
SUPABASE_KEY = 'sb_publishable_LdWS6GzuWHzwPA5OechHWQ_qoqHmx5k'

def sb(method, path, body=None):
    url = SUPABASE_URL + '/rest/v1/' + path
    headers = {
        'apikey': SUPABASE_KEY,
        'Authorization': 'Bearer ' + SUPABASE_KEY,
        'Content-Type': 'application/json',
        'Prefer': 'return=representation'
    }
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read())

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/events', methods=['GET'])
def get_events():
    return jsonify(sb('GET', 'events?order=created_at.desc'))

@app.route('/api/events', methods=['POST'])
def create_event():
    res = sb('POST', 'events', request.json)
    return jsonify(res[0] if isinstance(res, list) else res)

@app.route('/api/events/<id>', methods=['PUT'])
def update_event(id):
    res = sb('PATCH', 'events?id=eq.' + id, request.json)
    return jsonify(res[0] if isinstance(res, list) else res)

@app.route('/api/events/<id>', methods=['DELETE'])
def delete_event(id):
    sb('DELETE', 'events?id=eq.' + id)
    return jsonify({'ok': True})

@app.route('/api/jobs/<event_id>', methods=['GET'])
def get_jobs(event_id):
    return jsonify(sb('GET', 'jobs?event_id=eq.' + event_id + '&order=sort_order'))

@app.route('/api/jobs', methods=['POST'])
def create_job():
    res = sb('POST', 'jobs', request.json)
    return jsonify(res[0] if isinstance(res, list) else res)

@app.route('/api/jobs/<id>', methods=['PUT'])
def update_job(id):
    res = sb('PATCH', 'jobs?id=eq.' + id, request.json)
    return jsonify(res[0] if isinstance(res, list) else res)

@app.route('/api/jobs/<id>', methods=['DELETE'])
def delete_job(id):
    sb('DELETE', 'jobs?id=eq.' + id)
    return jsonify({'ok': True})

@app.route('/api/members/<event_id>', methods=['GET'])
def get_members(event_id):
    return jsonify(sb('GET', 'members?event_id=eq.' + event_id + '&order=sort_order'))

@app.route('/api/members', methods=['POST'])
def create_member():
    res = sb('POST', 'members', request.json)
    return jsonify(res[0] if isinstance(res, list) else res)

@app.route('/api/members/<id>', methods=['DELETE'])
def delete_member(id):
    sb('DELETE', 'members?id=eq.' + id)
    return jsonify({'ok': True})

@app.route('/api/shifts/<event_id>', methods=['GET'])
def get_shift(event_id):
    res = sb('GET', 'shifts?event_id=eq.' + event_id + '&order=created_at.desc&limit=1')
    return jsonify(res[0] if res else None)

@app.route('/api/shifts', methods=['POST'])
def save_shift():
    body = request.json
    sb('DELETE', 'shifts?event_id=eq.' + body['event_id'])
    res = sb('POST', 'shifts', body)
    return jsonify(res[0] if isinstance(res, list) else res)

if __name__ == '__main__':
    print('ブラウザで http://localhost:5000 を開いてください')
    app.run(debug=False, port=5000)