<div style="font-family: sans-serif; padding: 20px;">
    <h1>Create Product</h1>
    <a href="{{ route('products.index') }}">Back to List</a>
    <hr>

    <form method="POST" action="{{ route('products.store') }}">
        @csrf
            <div style="margin-bottom: 10px;"><label>Name:</label><br><input type="text" name="name" required></div>
    <div style="margin-bottom: 10px;"><label>Slug:</label><br><input type="text" name="slug" required></div>
    <div style="margin-bottom: 10px;"><label>Price:</label><br><input type="number" name="price" required></div>
    <div style="margin-bottom: 10px;"><label>Description:</label><br><input type="text" name="description" required></div>
    <div style="margin-bottom: 10px;"><label>Is_active:</label><br><input type="text" name="is_active" required></div>
        <br>
        <button type="submit" style="padding: 10px 20px;">Save</button>
    </form>
</div>
