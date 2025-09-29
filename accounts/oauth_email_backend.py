"""
OAuth 2.0 Email Backend for Microsoft 365
Handles email sending using OAuth authentication instead of basic SMTP.
"""

import requests
import msal
import logging
from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail.message import EmailMessage
from django.conf import settings

logger = logging.getLogger(__name__)


class OAuth2EmailBackend(BaseEmailBackend):
    """
    Custom email backend that uses Microsoft Graph API with OAuth 2.0 authentication
    instead of SMTP basic authentication.
    """
    
    def __init__(self, fail_silently=False, **kwargs):
        super().__init__(fail_silently=fail_silently, **kwargs)
        
        # Get OAuth settings from Django settings
        self.client_id = getattr(settings, 'MICROSOFT_CLIENT_ID', None)
        self.client_secret = getattr(settings, 'MICROSOFT_CLIENT_SECRET', None)
        self.tenant_id = getattr(settings, 'MICROSOFT_TENANT_ID', None)
        self.sender_email = getattr(settings, 'DEFAULT_FROM_EMAIL', None)
        
        if not all([self.client_id, self.client_secret, self.tenant_id, self.sender_email]):
            if not self.fail_silently:
                raise ValueError(
                    "Missing required OAuth settings: MICROSOFT_CLIENT_ID, "
                    "MICROSOFT_CLIENT_SECRET, MICROSOFT_TENANT_ID, DEFAULT_FROM_EMAIL"
                )
    
    def get_access_token(self):
        """
        Get OAuth 2.0 access token using client credentials flow.
        """
        try:
            # Create MSAL confidential client application
            authority = f"https://login.microsoftonline.com/{self.tenant_id}"
            app = msal.ConfidentialClientApplication(
                self.client_id,
                authority=authority,
                client_credential=self.client_secret,
            )
            
            # Acquire token for Graph API
            scopes = ["https://graph.microsoft.com/.default"]
            result = app.acquire_token_for_client(scopes=scopes)
            
            if "access_token" in result:
                logger.info("Successfully acquired OAuth access token")
                return result["access_token"]
            else:
                error_msg = f"Failed to acquire token: {result.get('error_description', 'Unknown error')}"
                logger.error(error_msg)
                if not self.fail_silently:
                    raise Exception(error_msg)
                return None
                
        except Exception as e:
            logger.error(f"Error acquiring access token: {str(e)}")
            if not self.fail_silently:
                raise
            return None
    
    def send_messages(self, email_messages):
        """
        Send a list of EmailMessage objects using Microsoft Graph API.
        """
        if not email_messages:
            return 0
        
        # Get access token
        access_token = self.get_access_token()
        if not access_token:
            return 0
        
        # Prepare headers for Graph API requests
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        sent_count = 0
        
        for message in email_messages:
            try:
                if self._send_single_message(message, headers):
                    sent_count += 1
            except Exception as e:
                logger.error(f"Failed to send email: {str(e)}")
                if not self.fail_silently:
                    raise
        
        return sent_count
    
    def _send_single_message(self, message, headers):
        """
        Send a single EmailMessage using Microsoft Graph API.
        """
        try:
            # Convert Django EmailMessage to Graph API format
            graph_message = self._convert_to_graph_format(message)
            
            # Microsoft Graph sendMail endpoint
            url = f"https://graph.microsoft.com/v1.0/users/{self.sender_email}/sendMail"
            
            # Send the email
            response = requests.post(url, json=graph_message, headers=headers, timeout=30)
            
            if response.status_code == 202:
                logger.info(f"Email sent successfully to {', '.join(message.to)}")
                return True
            else:
                error_msg = f"Graph API error {response.status_code}: {response.text}"
                logger.error(error_msg)
                if not self.fail_silently:
                    raise Exception(error_msg)
                return False
                
        except Exception as e:
            logger.error(f"Error sending email via Graph API: {str(e)}")
            if not self.fail_silently:
                raise
            return False
    
    def _convert_to_graph_format(self, django_message):
        """
        Convert Django EmailMessage to Microsoft Graph sendMail format.
        """
        # Build recipients list
        to_recipients = [{"emailAddress": {"address": addr}} for addr in django_message.to]
        cc_recipients = [{"emailAddress": {"address": addr}} for addr in (django_message.cc or [])]
        bcc_recipients = [{"emailAddress": {"address": addr}} for addr in (django_message.bcc or [])]
        
        # Determine content type (HTML or plain text)
        content_type = "HTML" if django_message.content_subtype == "html" else "Text"
        
        # Build Graph API message structure
        graph_message = {
            "message": {
                "subject": django_message.subject,
                "body": {
                    "contentType": content_type,
                    "content": django_message.body
                },
                "toRecipients": to_recipients
            }
        }
        
        # Add CC recipients if present
        if cc_recipients:
            graph_message["message"]["ccRecipients"] = cc_recipients
        
        # Add BCC recipients if present
        if bcc_recipients:
            graph_message["message"]["bccRecipients"] = bcc_recipients
        
        # Handle reply-to if specified
        if hasattr(django_message, 'reply_to') and django_message.reply_to:
            graph_message["message"]["replyTo"] = [
                {"emailAddress": {"address": addr}} for addr in django_message.reply_to
            ]
        
        return graph_message