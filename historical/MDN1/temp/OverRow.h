#include "CellRow.h"
/* OverRow
 - Created 2004-05-25?
 - Tested 2004-06-13 - dave approved
 - An array of 8 ints with data access functions
 - Behaves similar to CellRow except the limit to each
   cell is standard int limits, not |31|
*/


class OverRow
{
public:
	OverRow();
	OverRow(int CellIn[8]);
	OverRow(int in0, int in1, int in2, int in3, int in4
		, int in5, int in6, int in7);
	OverRow(CellRow &crIn);
	void putcell(int x, int newval);
	void putcell(int CellIn[8]);
	void putcell(int in0, int in1, int in2, int in3, int in4
		, int in5, int in6, int in7);
	void putcell(CellRow &crIn);
	int getcell(int x);
	void getcell(int cell[8]);
	void zero();
	OverRow operator+ (OverRow & orIn);
	OverRow operator= (CellRow & crIn);
	int operator== (OverRow &orIn);
	int operator!= (OverRow &orIn);

private:
	int CellBit[8];
};
