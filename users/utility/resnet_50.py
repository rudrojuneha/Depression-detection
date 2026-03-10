from django.conf import settings
import pandas as pd
import numpy as np
path = settings.MEDIA_ROOT + '\\' + 'depression.csv'
path1 = settings.MEDIA_ROOT + '\\' + 'no_depression.csv'
clean = pd.read_csv(path)
not_clean = pd.read_csv(path1)
clean['class'] = 1
not_clean['class'] = 0
combined_data = pd.concat([clean,not_clean])
new_data = combined_data[['tweet','class']]

import re
TEXT_CLEANING_RE = "@\S+|https?:\S+|http?:\S|[^A-Za-z0-9]+"

from wordcloud import STOPWORDS
STOPWORDS.update(['rt', 'mkr', 'didn', 'bc', 'n', 'm', 'im', 'll', 'y', 've', 'u', 'ur', 'don', 't', 's'])

def lower(text):
    return text.lower()

def remove_twitter(text):
    return re.sub(TEXT_CLEANING_RE, ' ', text)

def remove_stopwords(text):
    return " ".join([word for word in str(text).split() if word not in STOPWORDS])

def clean_text(text):
    text = lower(text)
    text = remove_twitter(text)
    text = remove_stopwords(text)
    return text

new_data = new_data.dropna()
new_data['tweet'] = new_data['tweet'].apply(clean_text)

from nltk.stem import WordNetLemmatizer

lematizer=WordNetLemmatizer()

def lemmatizer_words(text):
    return " ".join([lematizer.lemmatize(word) for word in text.split()])

new_data['tweet']=new_data['tweet'].apply(lambda text: lemmatizer_words(text))  

from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test = train_test_split(new_data['tweet'],new_data['class'],test_size=0.2,random_state=45)
from sklearn.feature_extraction.text import TfidfVectorizer
tf = TfidfVectorizer()
x_train_vec = tf.fit_transform(x_train)
x_test_vec = tf.transform(x_test)

def GaussinNB():
    from sklearn.naive_bayes import GaussianNB
    # from sklearn.metrics import accuracy_score
    nb = GaussianNB()
    nb.fit(x_train_vec.toarray(),y_train)
    y_pred = nb.predict(x_test_vec.toarray())
    from sklearn.metrics import accuracy_score,classification_report
    # acc = accuracy_score(y_pred,y_test)
    # report = classification_report(y_pred,y_test)
    accuracy = accuracy_score(y_test, y_pred) * 100
    print('Accuracy:', accuracy)
    from sklearn.metrics import precision_score
    precision1 = precision_score(y_test, y_pred) * 100
    print('Precision Score:', precision1)
    from sklearn.metrics import recall_score
    recall1 = recall_score(y_test, y_pred) * 100
    print('recall_score:',recall1)
    from sklearn.metrics import f1_score
    f1score1 = f1_score(y_test, y_pred) * 100
    print('f1score:',f1score1)
    return accuracy,precision1,recall1,f1score1

def hybrid_model():
    from sklearn.ensemble import ExtraTreesClassifier
    EC = ExtraTreesClassifier()
    EC.fit(x_train_vec.toarray(),y_train)
    y_pred = EC.predict(x_test_vec.toarray())
    from sklearn.metrics import accuracy_score,classification_report
    # acc = accuracy_score(y_pred,y_test)
    # report = classification_report(y_pred,y_test)
    accuracy = accuracy_score(y_test, y_pred) * 100
    print('Accuracy:', accuracy)
    from sklearn.metrics import precision_score
    precision1 = precision_score(y_test, y_pred) * 100
    print('Precision Score:', precision1)
    from sklearn.metrics import recall_score
    recall1 = recall_score(y_test, y_pred) * 100
    print('recall_score:',recall1)
    from sklearn.metrics import f1_score
    f1score1 = f1_score(y_test, y_pred) * 100
    print('f1score:',f1score1)
    return accuracy,precision1,recall1,f1score1


    


def predict(posting):
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.naive_bayes import GaussianNB
    from sklearn.svm import SVC
    nb = SVC()
    nb.fit(x_train_vec.toarray(),y_train)

    # input_text = ["customer service associate us, ca, san francisco novitex enterprise solutions, formerly pitney bowes management services, delivers innovative document communications management solutions help companies around world drive business process efficiencies, increase productivity, reduce costs improve customer satisfaction. almost 30 years, clients turned us integrate optimize enterprise-wide business processes empower employees, increase productivity maximize results. trusted partner, continually focus delivering secure, technology-enabled document communications solutions improve clients' work processes, enhance customer interactions drive growth. customer service associate based san francisco, ca. right candidate integral part talented team, supporting continued growth.responsibilities:perform various mail center activities (sorting, metering, folding, inserting, delivery, pickup, etc.)lift heavy boxes, files paper neededmaintain highest levels customer care demonstrating friendly cooperative attitudedemonstrate flexibility satisfying customer demands high volume, production environmentconsistently adhere business procedure guidelinesadhere safety procedurestake direction supervisor site managermaintain logs reporting documentation; attention detailparticipate cross-training perform duties assigned (filing, outgoing shipments, etc)operating mailing, copy scanning equipmentshipping &amp; receivinghandle time-sensitive material like confidential, urgent packagesperform tasks assignedscanning incoming mail recipientsperform file purges pullscreate files ship filesprovide backfill neededenter information daily spreadsheetsidentify charges match billingsort deliver mail, small packages minimum requirements:minimum 6 months customer service related experience requiredhigh school diploma equivalent (ged) requiredpreferred qualifications:keyboarding windows environment pc skills required (word, excel powerpoint preferred)experience running mail posting equipment plusexcellent communication skills verbal writtenlifting 55 lbs without accommodationswillingness availability work additional hours assignedwillingness submit pre-employment drug screening criminal background checkability effectively work individually team environmentcompetency performing multiple functional tasksability meet employer's attendance policy computer software"]
    input_text = [posting]
    

    input_data_features = tf.transform(input_text)
    # making prediction
    prediction = nb.predict(input_data_features.toarray())
    print(prediction)
    if (prediction[0] == 1):
        result = 'depression'
    else:
        result = 'no depression'
    return result