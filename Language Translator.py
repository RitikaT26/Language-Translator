from tkinter import *
from tkinter import messagebox
from googletrans import Translator

lang= Tk()
lang.title('Language Translator')
lang.geometry('700x400')
lang.config(background='#ffa375')

#---------heading---------------
label1= Label(lang, text='    LANGUAGE TRANSLATOR    ',anchor='center', font=('times new roman',36,'bold'),fg='#216c5c')
label1.place(x=0,y=10)

#---------instructions----------
label2= Label(lang, text='''INSTRUCTIONS:
* To translate text from one language to another, select the language of text in
dropdown 'Text Language' and the wanted language in dropdown 'Translation Language'.
* Next, enter the text to be translated in text box 'Text to Translate'.
* Then, press the 'Translate' button.
* The translated text will appear in 'Translated Text' text box.''',font=('times new roman',14),fg='#6c2131')
label2.place(x=15,y=100)

#---------commands--------------
def translate():
    lang1=drop_one.get()
    lang2=drop_two.get()
    text=text1.get()
    if lang1==lang2:
        messagebox.showwarning('Warning','Same language selected. Same text will appear')
        translation=text
    elif text=='':
        messagebox.showwarning('Warning','Please Enter Text')
    else:
        trans=Translator()
        translation=trans.translate(text, src=lang1, dest=lang2)
        
    if text2.get()=='':
        text2.insert(END,translation.text)
    elif text2.get is not None:
        text2.delete(0,END)
        text2.insert(END,translation.text)

#------------dropdowns----------
opt_lang=['English','Hindi','French','German','Spanish','Chinese (simplified)','Bengali','Marathi','Punjabi','Tamil','Telugu','Kannada','Malayalam','Odia','Urdu','Gujarati','Korean','Latin','Greek','Japanese','Nepali','Persian','Polish','Portuguese','Sindhi','Russian','Thai','Turkish','Arabic']
opt_lang.sort()
drop_one=StringVar(lang)
drop_two=StringVar(lang)

dropdown1=OptionMenu(lang, drop_one, *opt_lang)
dropdown1.place(x=200,y=250)

dropdown2=OptionMenu(lang, drop_two, *opt_lang)
dropdown2.place(x=550,y=250)

drop_one.set('English')
drop_two.set('English')

#-----labels and textboxes------
label3= Label(lang, text='Text Language: ', font=('times new roman',14))
label3.place(x=20,y=250)
label4= Label(lang, text='Translation Language: ',font=('times new roman',14))
label4.place(x=360,y=250)

label5= Label(lang, text='Text to Translate: ',font=('times new roman',14))
label5.place(x=20,y=300)
label6= Label(lang, text='Translated Text: ',font=('times new roman',14))
label6.place(x=360,y=300)

text1= Entry(lang, width=20)
text1.place(x=200, y=300)

t2=StringVar(lang)
text2= Entry(lang, textvariable=t2, width=20)
text2.place(x=550, y=300)


#---------translate button----------
button1= Button(lang, text='TRANSLATE', font=('times new roman',12), command=translate)
button1.place(x=300,y=350)



















lang.mainloop()
