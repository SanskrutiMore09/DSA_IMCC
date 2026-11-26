class Node:
  def __init__(self,value):
    self.data = value
    self.next = None

class SLL:
  def __init__(self):
    self.head = None 

  def append(self,new_node):
    if (self.head == None):
      self.head = new_node
    else :
      temp = self.head
      while (temp.next != None):
        temp = temp.next
      temp.next = new_node

  def insert(self,new_node,pos):
    if pos == 1:
      new_node.next = self.head
      self.head = new_node
    else :
      p = 1 
      temp = self.head 
      while (p != pos-1):
        temp = temp.next
        p += 1
      new_node.next = temp.next
      temp.next = new_node

  def delete(self,value):
    temp = self.head
    prev = None 

    if temp and temp.data == value :
      self.head = temp.next

    else :
      while temp and temp.data != value:
        prev = temp
        temp = temp.next
        if temp == None :
          print("value is not in the list ")
          return
      prev.next = temp.next
      temp = None

  def print(self):
    temp = self.head
    print("elements are :")
    while(temp):
      print(temp.data ,end=" ")
      temp = temp.next

s1 = SLL()
s1.append(Node(10))
s1.append(Node(20))
s1.append(Node(30))
s1.append(Node(40))
s1.print()
s1.insert(Node(35),4)
s1.print()
s1.delete(20)
s1.print()
s1.delete(650)
