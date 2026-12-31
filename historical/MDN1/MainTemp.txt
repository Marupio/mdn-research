#include <stdio.h>
#include <iostream.h>
#include <conio.h>
//#include "StaticMDN.h"
#include "Interface.cpp"
//#include "mainbits.cpp"
//#include "BinRow.h"

int main()
{
/*	BinRow A;
	int test[8], toprint[8], toprint2[8], count;
	test[0] = 1; //16384,49152
	test[1] = 0; //4096,12288
	test[2] = -1; //1024,3072
	test[3] = -1; //256,768
	test[4] = 1; //64,192
	test[5] = 0; //16,48
	test[6] = -1; //4,12
	test[7] = -1; //1,3
	A.putcell(test);
	printf("getcell(int): ");
	for(count = 0; count < 8; count++)
		toprint[count] = A.getcell(count);
	for(count = 0; count < 8; count++)
		printf("%d, ", toprint[count]);
	printf("\ngetcell(int[8]): ");
	A.getcell(toprint2);
	for(count = 0; count < 8; count++)
		printf("%d, ", toprint2[count]);


/*	OverRow orTop, orRight;
	int temp[8];
	CellBlock A(2);
	A.addcell(6,0,3,orRight,orTop);
	A.display();
	orRight.getcell(temp);
	printf("Right: %d, %d, %d, %d, %d, %d, %d, %d\n", temp[0], temp[1], temp[2], temp[3], temp[4], temp[5], temp[6], temp[7]);
	orTop.getcell(temp);
	printf("Top: %d, %d, %d, %d, %d, %d, %d, %d\n", temp[0], temp[1], temp[2], temp[3], temp[4], temp[5], temp[6], temp[7]);
	return 0;
*/


	Interface HUD;
	StaticMDN *ps32slot[12];
	StaticMDN *ps32temp;
	int count, base = 0, keyreturn = 0;
//Initilazation
	while ((base < 2) || (base > 32))
	{
		printf("Initialize in what base (2-32)? ");
		scanf( "%i", &base);
	}
	for (count = 0; count < 12; count++)
	{
		ps32temp = new StaticMDN;
		ps32temp->zero();
		ps32temp->setbase(base);
		ps32slot[count] = ps32temp;
	}
//Main program loop
	while (keyreturn == 0)
	{
		HUD.displayall(ps32slot);
		keyreturn = HUD.dokeyfunctions(ps32slot);
	}
//Clearing memory
//	delete [] ps32slot;
//	for (count = 0; count < 8; count ++)
//	{
//		delete *ps32slot[count];
//		ps32slot[count] = null;
//	}
//End
	return 0;
//*/
}
