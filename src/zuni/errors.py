"This Contains Zuni error Types"


class ZuniError(Exception):
    "The broad exception for application related Errors."


class AuthError(ZuniError):
    "For authentication related Errors."


class ConfigError(ZuniError):
    "This for Configuration related Errors."


class APIError(ZuniError):
    "For API related Errors"


class NetworkError(ZuniError):
    "For httpx client network errors"


class RateLimitError(ZuniError):
    "For rate limits"
