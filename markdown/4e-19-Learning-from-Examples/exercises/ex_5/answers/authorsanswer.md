1.  Yes

2.  Add new features; Train on less data

3.  Yes

4.  No

5.  Increase the training data size; Decrease model complexity; Train on a combination of your training data and your test data but test only on your test data. *Note:* Since we are facing overfitting we can increase the training data size or decrease the model complexity to combat this. Also, if we train on our test data our test loss will definitely improve dramatically, but you should *never* do this in practice because it defeats the purpose of testing, and will make performance worse when the model is deployed and used on new data.
