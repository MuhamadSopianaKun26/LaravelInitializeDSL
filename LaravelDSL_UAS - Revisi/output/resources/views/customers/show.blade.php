<div style="font-family: sans-serif; padding: 20px;">
    <h1>Show Customer</h1>
    <a href="{{ route('customers.index') }}">Back to List</a>
    <hr>
    
    <pre>{{ json_encode($customer, JSON_PRETTY_PRINT) }}</pre>
</div>
