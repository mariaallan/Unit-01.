from flask import Flask,request,jsonify,send_from_directory
from openai import OpenAI
import os
app=Flask(__name__)
@app.get('/')
def home():
 return send_from_directory('.', 'index.html')
@app.post('/ask')
def ask():
 try:
  client=OpenAI(api_key=os.environ['OPENAI_API_KEY'])
  q=request.get_json()['q']
  r=client.responses.create(model=os.getenv('OPENAI_MODEL','gpt-4.1-mini'),input=q,instructions='أنت الروبوت UNIT-01. أجب بلغة السؤال نفسها، العربية أو الإنجليزية، باختصار ووضوح.')
  return jsonify(answer=r.output_text)
 except Exception:
  return jsonify(error='تعذر الاتصال'),500
if __name__=='__main__':
 app.run(host='0.0.0.0',port=int(os.environ.get('PORT',5000)))
