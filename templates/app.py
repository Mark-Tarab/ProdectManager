from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = '123'

products = [
    {'name': 'phone', 'price': 3000, 'category': 'device'},
    {'name': 'notebook', 'price': 100, 'category': 'school'}
]

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        price = request.form.get('price')
        category = request.form.get('category')

        if any(item['name'] == name for item in products):
            flash('Такий товар вже є!')
        else:
            products.append({'name': name, 'price': int(price), 'category': category})

        return redirect(url_for('index'))

    selected_category = request.args.get('category', 'all')

    categories = sorted(list(set(item['category'] for item in products)))

    if selected_category != 'all':
        display_products = [p for p in products if p['category'] == selected_category]
    else:
        display_products = products

    return render_template(
        'index.html',
        products=display_products,
        categories=categories,
        selected_category=selected_category
    )

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(products):
        products.pop(index)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)