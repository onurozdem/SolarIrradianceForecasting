##
import os
import keras
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.preprocessing import MinMaxScaler
import pandas as pd
import matplotlib.pyplot as plt


##
#data read
data = pd.read_csv('./data/Izmir/all_solar_data.csv')

##
#column elimination

data = data.drop(['Year', 'Minute', 'Clearsky DHI', 'Clearsky DNI', 'Clearsky GHI', 'DHI', 'DNI'], axis=1)

##
data = data.drop(['Year', 'Month', 'Day', 'Hour', 'Minute', 'Clearsky DHI', 'Clearsky DNI', 'Clearsky GHI', 'DHI', 'DNI'], axis=1)
data = data[data['GHI'] > 0]

##
#split target
X = data.drop(['GHI'],axis=1).values
y = data['GHI'].values

##
#scaling all features

scaler = MinMaxScaler()
X_scale = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scale, y, test_size=0.33, shuffle=True, random_state=42)

##
model = keras.Sequential([
    keras.layers.Dense(32, kernel_initializer='normal', activation='relu', kernel_regularizer=keras.regularizers.L2(0.01), input_shape=(14,)),
    keras.layers.Dense(32, kernel_initializer='normal', kernel_regularizer=keras.regularizers.L2(0.01), activation='sigmoid'),
    keras.layers.Dense(32, kernel_initializer='normal', kernel_regularizer=keras.regularizers.L2(0.01), activation='relu'),
    keras.layers.Dense(1, kernel_initializer='normal')
])

model.compile(optimizer=keras.optimizers.Adadelta(), loss='mse', metrics=['mean_absolute_error', 'mean_squared_error'])


##
model = keras.Sequential([
    keras.layers.Dense(8, kernel_initializer='normal', activation='relu', kernel_regularizer=keras.regularizers.L2(0.01), input_shape=(14,)),
    keras.layers.Dense(4, kernel_initializer='normal', kernel_regularizer=keras.regularizers.L2(0.01), activation='relu'),
    keras.layers.Dense(1, kernel_initializer='normal')
])

model.compile(optimizer=keras.optimizers.Adadelta(), loss='mse', metrics=['mean_absolute_error', 'mean_squared_error'])

##
model = keras.Sequential([
    keras.layers.Dense(32, kernel_initializer='normal', activation='relu', kernel_regularizer=keras.regularizers.L2(0.01), input_shape=(11,)),
    keras.layers.Dense(32, kernel_initializer='normal', kernel_regularizer=keras.regularizers.L2(0.01), activation='relu'),
    keras.layers.Dense(1, kernel_initializer='normal')
])

model.compile(optimizer=keras.optimizers.Adadelta(), loss='mse', metrics=['mean_absolute_error', 'mean_squared_error'])

##
model = keras.Sequential([
    keras.layers.Dense(32, kernel_initializer='normal', activation='relu', kernel_regularizer=keras.regularizers.L1(0.01), input_shape=(14,)),
    keras.layers.Dense(32, kernel_initializer='normal', kernel_regularizer=keras.regularizers.L1(0.01), activation='relu'),
    keras.layers.Dense(1, kernel_initializer='normal')
])

model.compile(optimizer=keras.optimizers.Adadelta(), loss='mse', metrics=['mean_absolute_error', 'mean_squared_error'])

##

model.summary()

##
early_stopping_cb = keras.callbacks.EarlyStopping(monitor='val_loss', patience=20, verbose=1, mode='min', restore_best_weights=False)

history= model.fit(
    X_train, y_train,
    epochs=50,
    validation_data=(X_test, y_test),
    verbose=1,
    callbacks= [early_stopping_cb])

loss, mae, mse= model.evaluate(X_test, y_test, verbose=2)

print("Test-set Mean absolute error: {:5.2f}".format(mae))

##

loss, mae, mse= model.evaluate(X_test, y_test, verbose=2)

print("Test-set Mean absolute error: {:5.2f}".format(mae))

##

plt.figure(figsize=(10,10))

plt.subplot(2,2,1)
plt.plot(history.history['loss'], label='loss')
plt.plot(history.history['val_loss'], label='Validation Loss')
plt.legend()
plt.title('Training - Loss Function')

plt.subplot(2, 2, 2)
plt.plot(history.history['mean_absolute_error'], label='Mean absolute error')
plt.plot(history.history['val_mean_absolute_error'], label='Validation mean absolute error')
plt.legend()
plt.title('Train - MAE')

plt.show()

##

y_pred_test= model.predict(X_test).flatten()

# a = plt.axes(aspect='equal')
plt.scatter(y_test, y_pred_test)
plt.xlabel('True Values []')
plt.ylabel('Predictions []')

lims=[0, max(y_test)]
plt.xlim(lims)
plt.ylim(lims)
_ = plt.plot(lims, lims)

plt.show()

##

error= y_pred_test-y_test
plt.hist(error, bins=25)
plt.xlabel('Prediction Error [SalesPrice]')
_=plt.ylabel('Count')
plt.show()

##

from sklearn.metrics import r2_score
from sklearn.metrics import mean_squared_error

# Accuracy metrics :

y_pred_train= model.predict(X_train).flatten()

print("Accuracy obtained using x_train and x_val sets from the original x!")

print("Training accuracy: ",r2_score(y_train, y_pred_train))

print("Test accuracy: ",r2_score(y_test, y_pred_test))

print("Test mean-squared error: ",np.sqrt(mean_squared_error(y_test, y_pred_test)))
