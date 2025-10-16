import streamlit_authenticator as stauth

plain_pw = "1234"            # just a string, not a list
hasher = stauth.Hasher()
hashed_pw = hasher.hash(plain_pw)   # returns a bcrypt hash

print(hashed_pw)


#$2b$12$FoNzc6wtUANKnlwlOYYuE.CsPWWsgMlNh4v8rVam1R0zIi8ICGuAW