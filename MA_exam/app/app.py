from flask import Flask, render_template, request, redirect, url_for
from models import db, Post
import os

app = Flask(__name__)

# Конфигурация из переменных окружения
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')

# Инициализация БД
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    size = int(os.environ.get('PAGE_SIZE'))
    posts = Post.query.order_by(Post.created_at.desc()).limit(size).all()
    return render_template('index.html', posts=posts, 
                          app_name=os.environ.get('APP_NAME'),
                          page_size=size)

@app.route('/add', methods=['POST'])
def add_post():
    title = request.form['title']
    content = request.form['content']
    
    if title and content:
        post = Post(title=title, content=content)
        db.session.add(post)
        db.session.commit()
    
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_post(id):
    post = Post.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)