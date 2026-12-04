import logging

class RobloxDataError(Exception):
    """Custom exception for Roblox API anomalies."""
    pass

def process_roblox_payload(payload: dict):
    """Processes raw JSON payload from Roblox endpoint with edge-case handling."""
    logger = logging.getLogger('python-utils-64')
    
    try:
        if not isinstance(payload, dict):
            raise TypeError('Payload must be dictionary-like structure.')
        
        universe_id = payload.get('universeId')
        if universe_id is None:
            raise RobloxDataError('Missing universeId in payload.')
            
        if not isinstance(universe_id, int) or universe_id < 0:
            raise ValueError(f'Invalid universeId: {universe_id}')
            
        # Simulate niche data processing logic
        data_points = payload.get('data', [])
        return {
            'status': 'success',
            'processed_count': len(data_points),
            'uid': universe_id
        }
    except (TypeError, ValueError) as e:
        logger.warning(f'Payload structural anomaly: {e}')
        return {'status': 'rejected', 'error': str(e)}
    except RobloxDataError as e:
        logger.error(f'Roblox data integrity failure: {e}')
        return {'status': 'failed', 'error': 'api_malformed'}
    except Exception as e:
        logger.critical(f'Unexpected system state: {e}')
        return {'status': 'fatal'}