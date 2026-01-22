import tensorflow as tf
from preprocess import process
from model import model
from inference import predict

imgpath = "D:\\AI_Projects\\deepfake_thing\\testsuub\\o.jpeg"

processedimage  = process(imgpath)

print(predict(model, processedimage))




