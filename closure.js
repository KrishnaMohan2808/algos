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