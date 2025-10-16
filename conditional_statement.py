"""Determain the appropriate AWS service base on the user's requirement"""
def main():   
    # Define the user's requirement: file_storage, serverless_computing, virtual_server, other
    user_requirement = 'sddfdfaf'

    if user_requirement == 'file_storage':
        aws_service = S3
    elif user_requirement == 'virtual_server':
        aws_service = 'EC2'    
    elif user_requirement == 'serverless_computing':
        aws_service = 'Lamda'
    else:
        aws_service = 'Unknown'    

    # If none of the above condition match, set the service as 'Unknown'

    # Print the recommended AWS service based on the user's rewuriement
    # Check if the service is not 'Unknown'
    if user_requirement != 'Unknown':
        print(f"The AWS services required is {aws_service}.")
    else:    
        print(f"Error: The AWS service is {aws_service}.")

if __name__ == '__main__':
    main()    