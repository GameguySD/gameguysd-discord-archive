const messageRoot = "../messages/";

let allMessages = [];

async function loadChannels(){

    let response = await fetch("../messages/index.json");
    let data = await response.json();

    console.log(data);

}

loadChannels();