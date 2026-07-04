#Author= Kusalani Dandeniya
#Date= 26th nov 2022
#PYTHON COURSEWORK

print('...........Marks Analysis..........')

print()#release a space
     
def marks_acception(message,error_message):#function for marks validation 
    while True:
        try:
            marks=int(input(message))
            if marks%20 != 0 or  marks > 120:#check if marks %20 != 0 or marks>120
                print('Out of range')
            else:
                return marks
        except ValueError:
            print(error_message)
            continue
       
    
def check_output(Pass,Defer,Fail):#function for output check
    
    global count01,count02,count03,count04 #make these variables global

    global pro_list, mod_list,exc_list,retriever_list #make these variables global
    
    if Pass%20 != 0 or Defer%20 != 0 or Fail%20 !=0:  #check if Pass, Defer and Fail are in out of range
        print('Out of range')

    Total = Pass + Defer + Fail
    if Total == 120:
    
        if Pass == 120:
            print('Progress') # check if credits match progress outcome
            count01=count01+1 # check if credits match progress outcome
            pro_list.append([Pass , Defer , Fail]) # add Pass, Defer, Fail marks in to the pro_list

        
        elif Pass == 100:
            print('Progress(Module trailer)') #check if credits match progress(module trailer)
            count02 = count02+1 #increase module trailer count by 1
            mod_list.append([Pass , Defer , Fail])#add Pass Defer Fail marks to the mod_list
            
        elif Fail >= 80:#check if credits match exclude
            print('Exclude')
            count03 = count03+1#increase Exclude count by 1
            exc_list.append([Pass , Defer , Fail])#add Pass Defer Fail marks to the exc_list
            
        elif Pass <100 and Fail <=80:
            print('Do not progress - Module retriever')
            count04 = count04+1#increase Do not progress-module retriever count by 1
            retriever_list.append([Pass , Defer , Fail])#add Pass Defer fail marks to the retriever_list


   
    else:
        print('Total incorrect')
    

def abcd ():

    global count01,count02,count03,count04 #make these variables global


        
    count01 = 0
    count02 = 0
    count03 = 0
    count04 = 0


    global pro_list, mod_list,exc_list,retriever_list  #make these variables global

    
    pro_list = []
    mod_list = []
    exc_list = []
    retriever_list = []

    

    
    while True:

    
        
        Pass = marks_acception('Enter your credits at Pass:','integer required') #call marks_validation function
        Defer = marks_acception('Enter your credits at Defer:','integer requried')#call marks_validation function
        Fail = marks_acception('Enter your credits at Fail:','integer required')#call marks_validation function

        check_output(Pass,Defer,Fail) #call check_output function


        
       
        
        print()
        
        while True:
            
            decision =input('Would you like to enter another data set\n EDnter y to continue\n Enter q to quit:').lower()
            print()#
            print()

            if decision == 'y':#check if user wants to continue
                break  #break loop for check user opinion to continue program
            elif decision == 'q':#check if user wants to quit
                break #break loop for check user opinion to quit program
            else:
                print('Enter valid input')

        if decision == 'q':
            break
        
                
   
    print('\n---------------------------------------------------------------------')

    print('\nHISTOGRAM')#prints histrogram
    print()#release a space
    print('Progress',count01,'\t:','*'*count01)#print progress outcome
    print('Trailer',count02,'\t:','*'*count02)#print trailer outcome
    print('Retriever',count04,'\t:','*'*count04)#print retriever outcome
    print('Exclude',count03,'\t:','*'*count03)#print exclude outcome
    outcomes = count01 + count02 + count03 + count04 
    print('\n',outcomes,'outcomes in Total.')#print outcomes in total
    print('\n--------------------------------------------------------------------')        
       
    text_file = open('data_list.txt','w')#open a new text file
    
    for count05 in range(count01):
        pro_list1 = pro_list[count05]#save the variable in pro_list separately in pro_list1
        pro_list_string = str(pro_list1) #change that variable to str and save it in pro_list_string
        pro_data = "Progress - " + pro_list_string.strip('[]')+'\n'#remove \n and '[]' from a list element
        text_file.write(pro_data)#print string to text file

    for count06 in range(count02):
        mod_list1 = mod_list[count06] #save the variable in mod_list separately in mod_list1
        mod_list_string = str(mod_list1) #change that variable to str and save it in mod_list_string
        mod_data = 'Module trailer - ' + mod_list_string.strip('[]')+'\n'#remove \n and '[]' from a list element
        text_file.write(mod_data)#print string to text file
        
    for count07 in range(count03):
        exc_list1 = exc_list[count07] #save the variable in exc_list separately in exc_list1
        exc_list_string  = str(exc_list1) #change that variable to str and save it in  exc_list_string
        exc_data = 'Exclude - ' + exc_list_string.strip('[]')+'\n'#remove \n and '[]' from a list element
        text_file.write(exc_data)#print string to text file

    for count08 in range(count04):
        retriever_list1 = retriever_list[count08] #save the variable in retriever_list separately in retriever_list1
        retriever_list_string = str(retriever_list1) #change that variable to str and save it in  retriever_list_string
        retriever_data = 'Module retriever - ' + retriever_list_string.strip('[]')+'\n'#remove \n and '[]' from a list element
        text_file.write(retriever_data)#print string to text file
   
    text_file.close()#text file closed

def read_data():
    text_file = open('data_list.txt','r')#read s text from txt file
    print(text_file.read())#print a text file
    text_file.close()#text file closed
    
abcd()

read_data()#read data function
