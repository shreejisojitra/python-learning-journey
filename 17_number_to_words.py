phone=input("phone:")
digits_mapping={
    '1':'one',
    '2':'two',
    '3':'three',
    '4':'four',
    '5':'five',
    '6':'six',
    '7':'seven',
    '8':'eight',
    '9':'nine',
    '0':'zero',
}
output=""
for ch in phone:
    output+=digits_mapping.get(ch)+" "
print(output)
print("----------------new knowlage-----------------")
phone1=input("phone:")
digits_mapping1={
    '1':'one',
    '2':'two',
    '3':'three',
    '4':'four',

}
output1=""
for ch in phone1:
    output1+=digits_mapping1.get(ch,'!') + " "#here we have only 4 number words so 5 to zero print !
print(output1)