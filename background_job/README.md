# Background Job


## Which input needs a retry
When passing input to an endpoint, the word "fail" or a hiccup will result in inngest function retries up to 3 times. This is different then missing input and invalid input. Missing input will throw a 400 while invalid input will throw a 402. Missing and invalid inputs do not result in retries, only a mistake will.


