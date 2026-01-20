document.addEventListener("DOMContentLoaded", function() {
    // Cart storage
    const cart = {};
    const cartItems = document.getElementById("cart-items");
    const cartTotal = document.getElementById("cart-total");
    const checkoutBtn = document.getElementById("checkout-btn");

    // Loop through all coffee orders
    document.querySelectorAll('.coffee-order').forEach(function(order) {
        const decrease = order.querySelector('.decrease');
        const increase = order.querySelector('.increase');
        const quantity = order.querySelector('.quantity');
        const addToCart = order.querySelector('.btn-add');
        const itemName = order.querySelector('h3').textContent;
        const itemPrice = parseInt(order.querySelector('p').textContent.replace('₱',''));

        // Quantity controls
        decrease.addEventListener('click', function() {
            let val = parseInt(quantity.textContent);
            if(val > 0) quantity.textContent = val - 1;
        });

        increase.addEventListener('click', function() {
            let val = parseInt(quantity.textContent);
            quantity.textContent = val + 1;
        });

        // Add to cart
        addToCart.addEventListener('click', function() {
            const qty = parseInt(quantity.textContent);
            if(qty === 0) return alert("Please select quantity!");

            // Add/update cart
            if(cart[itemName]) {
                cart[itemName].quantity += qty;
            } else {
                cart[itemName] = { price: itemPrice, quantity: qty };
            }

            // Update sidebar cart
            updateCart();

            // Reset quantity
            quantity.textContent = 0;
        });
    });

    // Function to update cart sidebar
    function updateCart() {
        cartItems.innerHTML = '';
        let total = 0;

        for(let name in cart) {
            const li = document.createElement('li');
            li.textContent = `${name} x ${cart[name].quantity}`;
            const priceSpan = document.createElement('span');
            priceSpan.textContent = `₱${cart[name].price * cart[name].quantity}`;
            li.appendChild(priceSpan);
            cartItems.appendChild(li);

            total += cart[name].price * cart[name].quantity;
        }

        cartTotal.textContent = `Total: ₱${total}`;
    }

    // Checkout button
    checkoutBtn.addEventListener('click', function() {
        if(Object.keys(cart).length === 0) return alert("Your cart is empty!");
        let message = "Your order will be delivered:\n\n";

        for(let name in cart) {
            message += `${name} x ${cart[name].quantity}\n`;
        }

        message += cartTotal.textContent + "\n\nThank you for ordering!";
        alert(message);

        // Reset cart
        for(let name in cart) delete cart[name];
        updateCart();
    });
});
