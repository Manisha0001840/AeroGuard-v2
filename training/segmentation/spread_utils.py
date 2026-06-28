"""
====================================================
AeroGuard v2

Fire Spread Estimation Utility

This module estimates wildfire spread based on
the outputs of the AI models.

Inputs:
- Burned Area Percentage
- Fire Count
- Smoke Count

Outputs:
- Spread Speed
- Spread Direction
- Containment Priority
- Estimated Future Burned Area
====================================================
"""


def estimate_fire_spread(

    burned_percent,

    fire_count,

    smoke_count

):
    """
    Estimate wildfire spread using simple rule-based logic.

    Parameters
    ----------
    burned_percent : float
        Percentage of burned area predicted by U-Net.

    fire_count : int
        Number of detected fire regions.

    smoke_count : int
        Number of detected smoke regions.

    Returns
    -------
    tuple
        (
            spread_speed,
            spread_direction,
            containment_priority,
            estimated_area
        )
    """

    # -----------------------------------------
    # Estimate Spread Speed
    # -----------------------------------------

    if burned_percent >= 40:

        spread_speed = "Rapid"

    elif burned_percent >= 20:

        spread_speed = "Moderate"

    else:

        spread_speed = "Slow"

    # -----------------------------------------
    # Estimate Direction
    #
    # NOTE:
    # Since we do not yet have wind data,
    # this is a placeholder value.
    # Later this can be replaced using
    # weather API information.
    # -----------------------------------------

    spread_direction = "Unknown"

    # -----------------------------------------
    # Containment Priority
    # -----------------------------------------

    risk_score = (
        burned_percent +
        fire_count * 10 +
        smoke_count * 5
    )

    if risk_score >= 50:

        containment_priority = "Immediate"

    elif risk_score >= 20:

        containment_priority = "High"

    else:

        containment_priority = "Normal"

    # -----------------------------------------
    # Estimated Future Burned Area
    #
    # Simple estimation:
    # Increase current burned area by 15%.
    # Cap at 100%.
    # -----------------------------------------

    estimated_area = min(
        burned_percent * 1.15,
        100
    )

    return (

        spread_speed,

        spread_direction,

        containment_priority,

        round(estimated_area, 2)

    )
    