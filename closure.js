const createSecret = (secret) => {
    return {
        getsecret: () => secret,
        setsecret: (newSecret) => {
            secret = newSecret;
    }
}
}

const mySecret = createSecret('my secret value');
console.log(mySecret.getsecret()); //

mySecret.setsecret('new secret value');
console.log(mySecret.getsecret()); // new secret value

// A closure gives you access to an outer function’s scope from 
// an inner function. When functions are nested, the inner 
// functions have access to the variables declared in the 
// outer function scope, even after the outer function has 
// returned