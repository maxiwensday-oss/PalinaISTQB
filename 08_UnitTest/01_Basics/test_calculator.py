import unittest 
from calculator import add, subtract, multiply, divide 




class TestCalculator(unittest.TestCase):
    
    def test_add_positive_numbers(self):
        self.assertEqual( add(3,5) ,  8 ) 
        self.assertEqual( add(30,50) ,  80 )  
        self.assertEqual( add(13,15) ,  28 )
    
    
    
    def test_add_negative_numbers(self):
        self.assertEqual( add(-3,-5) , -8 )


    def test_divide_positive_numbers(self):
        self.assertEqual( divide(10,2)  ,  5)
  
  
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)
    

    def test_multiply_negative_numbers(self):
        self.assertEqual( multiply(-3,-5) , 90)
        self.assertEqual( multiply(-3,-0) , 100)
        
    def test_multiply_positive_numbers(self):
        self.assertEqual( multiply(10,2) , 20)
        self.assertEqual( multiply(10,0) , 0)
        
    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-5, -6), 1)
        self.assertEqual(subtract(-3, -56), 53)
        self.assertEqual(subtract(-0, -3), 3)
    
    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(7, 8), -1)
        self.assertEqual(subtract(18, 6), 12)
        
        
    # Exercise 1: here is your code ( write the rest of the test cases )



if __name__ == "__main__":
    unittest.main()