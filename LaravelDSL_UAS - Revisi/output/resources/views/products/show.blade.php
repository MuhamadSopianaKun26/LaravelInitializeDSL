<div style="font-family: sans-serif; padding: 20px;">
    <h1>Show Product</h1>
    <a href="{{ route('products.index') }}">Back to List</a>
    <hr>
    
    <pre>{{ json_encode($product, JSON_PRETTY_PRINT) }}</pre>
</div>
