#COMPUTING THE VALUE OF PIE TO 1 MILLION DIGITS AND SAVING IT IF POSSIBLE.
#INSANE COMPUTATIONAL CAPABILITY OF PYTHON IS THIS ONE.
import time
import multiprocess
from multiprocess import pool
import decimal
from decimal import Decimal, getcontext

"""With this algorithm one could easily compute the value of pie to 1 trillion.The current world record is
100 trillion digits done in year 2022 and it took 158 days on supercomputer. The file size was nearly 
100 terabytes.It's like travelling to moon back and forth 500 times in a book of 10pt font,if ever written in 
a book!"""

COUNT=1000000
def pie(n):
    getcontext().prec=1000000
    C=426880 * decimal.Decimal(10005).sqrt()
    K=Decimal(6)
    M=Decimal(1)
    X=Decimal(1)
    L=Decimal(13591409)
    S=L

    #Chudnovsky algorithm.Long live babulensky!
    for K in range(1,1000000):
        M=M*(K**3-16*K)//(K**3)
        L+=545140134
        X*=-262537412640768000
        S+=Decimal(M*L)/X
        K+=12
        if K % 1000==0:
            print(f"Progress: {K:,} terms precessed..")
    pi=C/S
    pi_str=str(pi)
    print(f"Pi is computed! \n")
    # print(f"Pie={pi_str}.\n\n")
    print(f'Pi={pi_str[:50]}....\n')
    print(f'Last 50 digits: ....{pi_str[-50:]}')
    # Saving the file..
    with open("pie.txt", "w") as f:
        f.write(pi_str)  # Skips 3.
        print("Saved to pie.txt")



if __name__=='__main__':
    pie(100000)
#         pools=multiprocess.Pool(1)
#         start=time.time()
#         pools.apply_async(pie, args=(COUNT,))
#         pools.close()
#         pools.join()
#         print('Computation of pie begins....')
#         print(f'Took {time.time() - start: .2f} seconds.')

"""Note:- i couldn't go beyond 57000 terms and need to tail-recursion to go further."""
