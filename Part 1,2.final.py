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
    
    global count1,count2,count3,count4 #make these variables global

    global pro_list, mod_list,exc_list,retriever_list #make these variables global
    
    if Pass%20 != 0 or Defer%20 != 0 or Fail%20 !=0:  #check if pass, defer and fail are out of range
        print('Out of range')

    Total = Pass + Defer + Fail
    if Total == 120:
    
        if Pass == 120:
            print('Progress') # check if credits match progress outcome
            count1=count1+1 # check if credits match progress outcome
            pro_list.append([Pass , Defer , Fail]) # add pass defer fail marks to the pro_list

        
        elif Pass == 100:
            print('Progress(Module trailer)') #check if credits match progress-madule trailer
            count2 = count2+1 #increase module trailer count by 1
            mod_list.append([Pass , Defer , Fail])#add Pass Defer Fail marks to the mod_list
            
        elif Fail >= 80:#check if credits match exclude
            print('Exclude')
            count3 = count3+1#increase Exclude count by 1
            exc_list.append([Pass , Defer , Fail])#add Pass Defer Fail marks to the exc_list
            
        elif Pass <100 and Fail <=80:
            print('Do not progress - Module retriever')
            count4 = count4+1#increase Do not progress-module retriever count by 1
            retriever_list.append([Pass , Defer , Fail])#add Pass Defer fail marks to the retriever_list


   
    else:
        print('Total incorrect')


def main_function ():

    global count1,count2,count3,count4 #make these variables global


        
    count1 = 0
    count2 = 0
    count3 = 0
    count4 = 0


    global pro_list, mod_list,exc_list,retriever_list #make these variables global

    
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
            
            decision =input('Would you like to enter another set of data\n enter y to continue\n enter q to quit:').lower()
            print()
            print()

            if decision == 'y':#check if user wants to continue
                break  #break loop for check user opinion to continue program
            elif decision == 'q':#check if user wants to quit
                break #break loop for check user opinion to quit program
            else:
                print('enter valid input')

        if decision == 'q':
            break

    print('\n---------------------------------------------------------------------')

    print('\nHISTOGRAM')#prints histrogram
    print()#release a space
    print('Progress',count1,'\t:','*'*count1)#print progress outcome
    print('Trailer',count2,'\t:','*'*count2)#print trailer outcome
    print('Retriever',count4,'\t:','*'*count4)#print retriever outcome
    print('Exclude',count3,'\t:','*'*count3)#print exclude outcome
    outcomes = count1 + count2 + count3 + count4 
    print('\n',outcomes,'outcomes in Total.')#print outcomes in total
    print('\n--------------------------------------------------------------------')
    

        
                

   
    for pro_count in range(count1):
        pro_list1 = pro_list[pro_count]#save the variable in pro_list separately in pro_list1
        pro_list_string = str(pro_list1) #change that variable to str and save it in pro_list_string
        print("Progress - ",pro_list_string.strip('[]'))#removes '[]' character
        

    for mod_count in range(count2):
        mod_list1 = mod_list[mod_count] #save the variable in mod_list separately in mod_list1
        mod_list_string = str(mod_list1) #change that variable to str and save it in mod_list_string
        print('Module trailer - ',mod_list_string.strip('[]'))#removes '[]' character


    for exc_count in range(count3):
        exc_list1 = exc_list[exc_count] #save the variable in exc_list separately in exc_list1
        exc_list_string  = str(exc_list1) #change that variable to str and save it in  exc_list_string
        print('Exclude - ',exc_list_string.strip('[]'))#removes '[]' character

    for retriever_count in range(count4):
        retriever_list1 = retriever_list[retriever_count] #save the variable in retriver_list separately in retriever_list1
        retriever_list_string = str(retriever_list1) #change that variable to str and save it in  retriever_list_string
        print('Module retriever - ',retriever_list_string.strip('[]'))#removes '[]' character
 



main_function()#serves as the starting point for program execution

